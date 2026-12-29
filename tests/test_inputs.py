"""The committed inputs themselves: categories, exclusion rules, judging guide and decisions.

The candidates are written here, so no downloaded snapshot is needed. Only the
test that compares the decisions with the real candidates needs the snapshots.
"""

import json
import re
import shutil
import unicodedata
from urllib.parse import urlsplit

import pytest

from ekotoba import cli
from ekotoba.cli import DESIGN_PLACES, main
from ekotoba.dataset import CREATOR_DOMAIN, normalise
from pipeline.build import LAST_ID_BEFORE_RECORDS, BuildError, build
from pipeline.selection import THRESHOLD, record
from pipeline.records import LAST_ID_BEFORE_DESIGN
from pipeline.sources import SourceError, read_claims
from test_selection import (  # noqa: F401 (root is a fixture)
    INPUTS, listed, read_rows, root, save, select, write_rows, write_sources,
)

MAIN_CATEGORIES = [
    "subject", "body", "hair", "face", "pose", "clothing", "objects", "nature", "scene", "composition",
    "light-colour", "style", "symbols", "overlays", "design",
]
CREATOR_FIELDS = [
    "fine-art", "photography", "film", "animation", "comics", "illustration", "graphic-digital", "architecture",
    "interior", "product", "fashion",
]
TYPE_ORIGINS = [
    "ja-stage", "ja-acg", "ja-popular", "zh-stage", "zh-modern", "ko-stage", "ko-modern", "west-stage", "west-modern",
    "folklore", "general",
]
PLACED = {  # the examples of the spec for words that combine two parts
    "torn_shorts": "clothing/bottoms-dresses",
    "grey_shirt": "clothing/tops",
    "blonde_hair": "hair/colour",
    "muscular_female": "body/build",
    "holding_sword": "pose/holding",
    "lifting_person": "pose/interaction",
    "cat_ears": "body/non-human",
    "nurse": "subject/occupation",
    "lens_flare": "light-colour/effects",
    "film_grain": "style/effects",
}
FORMER_LAYOUT = {  # the examples of the spec that are entries already; "rule of thirds" is not one yet
    "negative_space": "composition/arrangement",
    "symmetry": "composition/arrangement",
    "cover": "composition/work-form",
    "4koma": "composition/work-form",
    "poster_(medium)": "composition/work-form",
    "cropped_head": "composition/framing",
}
EXPLICIT = {
    "sex": "pose/sexual-acts",
    "cum": "body/sexual-fluids",
    "dildo": "objects/sex-toys",
    "nipples": "body/parts",
    "completely_nude": "clothing/wearing-state",
}
REINCLUDED = {  # the tags that inputs/exclusions.jsonl held until 2026-12-25, and the place each took
    "kodomo_doushi": "subject/relationship",
    "kono_lolicon_domome": "overlays/speech-text",
    "loli": "subject/gender-age",
    "mesugaki": "subject/gender-age",
    "onee-loli": "subject/relationship",
    "onee-shota": "subject/relationship",
    "onii-shota": "subject/relationship",
    "oppai_loli": "body/build",
    "shortstack": "body/build",
    "shota": "subject/gender-age",
    "training_bra": "clothing/tops",
}
MAPPED_TAGS = """
3d abstract acrylic_paint_(medium) airbrush_(medium) analogous_colors art_nouveau backlighting ballpoint_pen_(medium)
bloom bokeh calligraphy_brush_(medium) caustics charcoal_(medium) chibi chromatic_aberration collage
colored_pencil_(medium) crayon_(medium) cyberpunk depth_of_field dithering embroidery film_grain glitch
gouache_(medium) graffiti greyscale halftone hatching_(texture) isometric latte_art_(medium) lens_flare lineart
marker_(medium) mixed_media monochrome motion_blur nihonga oil_painting_(medium) origami painting_(medium)
paper_cutout_(medium) papercraft_(medium) pastel_(medium) pastel_colors photo_(medium) photorealistic pixel_art
print_(medium) screentones sepia silhouette sketch stained_glass steampunk sunbeam vignetting watercolor_(medium)
""".split()  # candidates by their use alone, so not style terms, that a mapping gives names and descriptions
WRONG_SENSES = {  # tag or term -> the item and article that its name leads to, but that mean something else
    "brush_stroke": ("Q4979739", "Brushstroke"),  # one painting of that name
    "butterfly_lighting": ("Q5002923", "Butterfly (lighting)"),  # a frame that holds cloth in front of a lamp
    "dunhuang_style": ("Q43286", "Mogao Caves"),  # the place
    "halation": ("Q4774373", "Anti-halation backing"),  # the film layer that prevents it
    "spot_color": ("Q1751288", "Spot color"),  # a printing ink
    "synthwave": ("Q19938910", "Synthwave"),  # the music
}

TRIAL = {  # key -> its subcategory, and its kind in required.jsonl
    "style:disposable_camera": ("style/look", "style"),
    "style:technicolor": ("style/look", "style"),
    "ink_wash_animation": ("style/look", "style"),
    "style:webtoon": ("style/look", "style"),
    "new_year_picture": ("style/movement", "style"),
    "style:ps1_realtime": ("style/look", "style"),
    "backlighting": ("light-colour/direction", "term"),
    "rule_of_thirds": ("composition/arrangement", "term"),
    "author:makoto_shinkai": ("creator/animation", None),
    "author:qi_baishi": ("creator/fine-art", None),
}
ERAS = {  # family -> one common style made without a computer and one made with it, where the family has both
    "photography": ("style:daguerreotype", "style:y2k_digicam"),
    "film-tv": ("style:film_noir", "style:webcam_frame"),
    "animation": ("clay_animation", "style:pixar_3d_animation"),
    "drawing-painting": ("impressionism", "digital_painting"),
    "print-graphic": ("etching", "flat_design"),
    "3d-games": (None, "style:voxel"),
}
CHECKED_TERMS = (  # the ten that the specification requires
    "rule_of_thirds", "leading_lines", "diagonal_composition", "frame_within_a_frame", "negative_space",
    "top_lighting", "underlighting", "backlighting", "sidelighting", "three-point_lighting",
)
NAMED_CREATORS = {  # common style -> the creators that its texts name as its makers and that have an entry
    "1980s_90s_hong_kong_neon_cinema": ["author:wong_kar_wai"],
    "art_nouveau": ["author:much_cover"],
    "calendar_poster": ["author:zheng_mantuo"],
    "cubism": ["author:georges_braque", "author:picasso"],
    "cyanotype": ["author:anna_atkins"],
    "gekiga": ["author:takao_saito"],
    "impressionism": ["author:cezan"],
    "ligne_claire": ["author:herge"],
    "pointillism": ["author:seurat"],
    "pop_art": ["author:lichtenstein"],
    "puppet_stop_motion_animation": ["author:jiri_trnka"],
    "style:bauhaus": ["author:laszlo_moholy_nagy"],
    "style:direct_on_film_animation": ["author:norman_mclaren"],
    "style:giallo": ["author:mario_bava"],
    "style:hollywood_glamour_portrait": ["author:george_hurrell"],
    "style:paint_on_glass_animation": ["author:aleksandr_petrov", "author:caroline_leaf"],
    "style:showa_retro_anime": ["author:osamu_dezaki"],
    "style:silhouette_cutout_animation": ["author:lotte_reiniger"],
    "style:wuxia_manhua": ["author:ma_wing_shing"],
}
GENERAL_NOTICE_SITES = {"www.ithome.com", "www.scantips.com"}  # "all rights reserved", and nothing on quoting
# They forbid reprinting.
BANNED_SITES = {
    "www.theartstory.org", "www.bfi.org.uk", "www.4gamer.net", "www.ghibli-museum.jp", "fstoppers.com", "personal.canon.jp",
    "global.canon",
}
# The scan of 2026-12-27 found these; the entries below cite them since before it.
BARRED_LATER = {
    "dazeddigital.com", "20min.ch", "hairromance.com", "sohu.com", "elleuk.com", "mymodernmet.com", "npr.org",
}
CITED_BEFORE_THE_LATER_SCAN = {
    "dunhuang_style", "gongbi", "lianhuanhua", "chinese_paper_cut_animation", "korean_realistic_online_game",
    "radial_composition", "s_curve_composition", "design:coromandel_screen", "author:k_hole", "author:vetements",
    "author:wan_guchan",
}
# They forbid automated reading. The entries were verified before the scan of 2026-12-26 found that.
BARRED_SITES = BARRED_LATER | {
    "fashionsnap.com", "slrlounge.com", "photographylife.com", "analoguewonderland.co.uk", "royaltalens.com", "order.capture.com",
    "hackaday.com", "digitalcameraworld.com", "treccani.it", "popsci.com", "astronomy.com", "tate.org.uk", "studiobinder.com",
    "nationalgeographic.com", "fashionunited.com", "richardphotolab.com", "cinestillfilm.com", "minnacamera.com",
    "dictionnaire-academie.fr", "skylum.com", "color-meanings.com", "glass.photo",
}
# The scan of 2026-12-28 added these. They hold for the clothing words added then; older entries may cite them.
BARRED_FOR_CLOTHING = {
    "bustle.com", "elitedaily.com", "encyclopedia.com", "homesandgardens.com", "inverse.com", "livingetc.com",
    "marieclaire.co.uk", "marieclaire.com", "nylon.com", "romper.com", "smartlog.jp", "thezoereport.com",
    "wallpaper.com", "whowhatwear.com", "wmagazine.com", "womanandhome.com", "analogshift.com", "asos.com",
    "baila.hpplus.jp", "blacklapel.com", "brahmin.com", "brooksbrothers.com", "cabourn.com", "camolots.com",
    "dictionary.com", "eleminist.com", "gearpatrol.com", "hbx.com", "herinterest.com", "hespokestyle.com",
    "highsnobiety.com", "history.com", "ironheart.co.uk", "mentalfloss.com", "midnightvelvet.com", "outfittrends.com",
    "papermag.com", "popovleather.com", "primermagazine.com", "propercloth.com", "rothco.com", "scmp.com",
    "ssense.com", "standardandstrange.com", "stylerave.com", "thehouseoffoxy.com", "thesource.com", "vice.com",
    "view.asiae.co.kr", "whowhatwear.co.uk", "wwd.com", "hypebeast.com", "britannica.com", "today.line.me",
    "sewguide.com", "luxe.digital", "nooteboomtextiles.com", "taylorstitch.com", "kamakurashirts.com",
    "irishtimes.com", "pierstbarth.com", "barocco.com", "loopedinlooks.com", "tokyolife.co.jp", "sothebys.com",
    "theweek.com", "connerhats.com", "bestreviews.com", "themodestman.com", "japan-avenue.com", "woolmark.com",
    "woolmark.jp", "substack.com", "manofmany.com", "fatherly.com", "schottnyc.com", "thefield.co.uk",
    "countrylife.co.uk", "ourlette.com", "rakuten.co.jp", "rakuten.ne.jp", "elle.com", "thecreativecurator.com",
    "textileglossary.com", "mellysews.com", "pastemagazine.com", "puracashmere.com", "strathberry.com",
    "sciencehistory.org", "vitalydesign.com", "degsandsal.com", "menswearhouse.com", "feebee.com.tw", "jckonline.com",
    "inquirer.com", "irishexaminer.com", "ehow.com", "hm.com", "mammut.com",
    "popbee.com", "mottandbow.com", "rovedesigns.com", "roxy.com",
    "arneclo.com", "hpplus.jp", "alphaindustries.com", "brilliantearth.com",
}
VERIFIED_BEFORE_THE_SCAN = {
    "style:super8_home_movie", "style:y2k_digicam", "high-key_lighting", "direct_on_camera_flash",
}
NO_AI_SITE = "animationobsessive.substack.com"  # it also forbids the use by AI, so nobody paraphrased it
TRACED = {  # key -> host of the page that retold foreign material, host of a source that replaces it
    "synthwave": ("zh.moegirl.org.cn", "en.wikipedia.org"),
    "style:ps1_realtime": ("www.gcores.com", "www.copetti.org"),
    "style:silhouette_cutout_animation": ("www.chinawriter.com.cn", "jeunepublic.veocinemas.fr"),
    "anime_coloring": ("zh.moegirl.org.cn", "ja.wikipedia.org"),
}
DUPLICATE_CREATOR = "author:moebius_comics"
SEXUALISES_MINORS = {"author:jock_sturges", "author:larry_clark"}
ABOUT_THE_PERSON = ("founder of Futurism", "Eleanor", "Thompson", "Self-taught", "shamanic artist", "freaks")
NAMED_MOVEMENTS = {
    "baroque", "impressionism", "ukiyo-e", "cubism", "style:dada", "style:bauhaus", "style:hudson_river_school",
}
FORMER_MOVEMENTS = {"science_fiction", "fantasy", "horror_(theme)", "cyberpunk", "steampunk"}
REFUTED = {  # tag or term -> language -> the names of something else that the sources gave it
    "lens_flare": {"zh": {"漏光"}},  # light leak
    "blue_hour": {"zh": {"魔幻時刻"}},  # magic hour, of which the blue hour is one part
    "blueprint_(medium)": {"ja": {"図面"}, "en": {"pellet print (positive)"}},  # any drawing; another process
    "backlighting": {"zh": {"輪廓光"}},  # rim light
    "close-up": {"zh": {"大特寫"}},  # extreme close-up
}


NAMES_OF_ANOTHER_THING = {  # key -> language -> names that a source gave it, but that mean something else
    "design:japanese_traditional_style": {"zh": {"和室"}, "ja": {"和室"}, "en": {"washitsu"}},  # the room
    "design:hammered_finish": {"ja": {"鎚起"}},  # raising a vessel from a sheet
    "design:powder_coating": {"zh": {"粉末塗料"}},  # the powder
    "design:scalloped": {"zh": {"扇形"}},  # the shape of a fan
    "design:exposed_concrete": {"zh": {"混凝土"}},  # any concrete
    "design:taishi_chair": {"ja": {"太師椅"}},  # the folding armchair of the Song dynasty
}
EXAMPLES = {  # the searches that the spec names -> the English name of the word that each means
    "簷口": "cornice",
    "床之間": "tokonoma",
    "一體成型機身": "unibody",
    "A 字輪廓": "A-line",
    "粗花呢": "tweed",
    "千鳥格": "houndstooth",
    "陽極氧化鋁": "anodized",
    # Usual words found missing later.
    "流線型": "Streamline Moderne",
    "翼背椅": "wing chair",
    "A字輪廓": "A-line",
    "軒蛇腹": "cornice",
    "anodized aluminum": "anodized",
}
DESIGN_RESEARCH = INPUTS.parent / "docs" / "loom" / "2026-12-25-expand-design-fields" / "research"
CAMERA_RESEARCH = INPUTS.parent / "docs" / "loom" / "2026-12-26-expand-camera-colour" / "research"
HAIR_RESEARCH = INPUTS.parent / "docs" / "loom" / "2026-12-27-complete-hairstyle-words" / "research"
CLOTHING_RESEARCH = INPUTS.parent / "docs" / "loom" / "2026-12-28-complete-modern-clothing-words" / "research"


def categories():
    domains = json.loads((INPUTS / "categories.json").read_text(encoding="utf-8"))["domains"]
    return [category for domain in domains for category in domain["categories"]]


def tag(name):
    return (name, 0, 5000, "", "", "", "")


def test_categories_are_the_agreed_ones_with_unique_qualified_ids():
    ids = [subcategory["id"] for category in categories() for subcategory in category["subcategories"]]

    assert [category["id"] for category in categories()] == [*MAIN_CATEGORIES, "creator", "stock-character"]
    assert [name for name in ids if name.startswith("creator/")] == [f"creator/{field}" for field in CREATOR_FIELDS]
    origins = [name.removeprefix("stock-character/") for name in ids if name.startswith("stock-character/")]
    assert origins == TYPE_ORIGINS
    assert {"style/look", *FORMER_LAYOUT.values()} <= set(ids)
    assert len(ids) == len(set(ids))
    for category in categories():
        for subcategory in category["subcategories"]:
            assert re.fullmatch(rf"{category['id']}/[a-z]+(-[a-z]+)*", subcategory["id"])


def test_design_places_have_the_names_that_the_lookup_uses():
    [design] = [category for category in categories() if category["id"] == "design"]

    named = {place["id"]: place["name"]["zh"] for place in design["subcategories"]}
    assert named == {f"design/{place}": name for place, name in DESIGN_PLACES.items()}


def test_guide_names_only_existing_categories():
    ids = {subcategory["id"] for category in categories() for subcategory in category["subcategories"]}
    guide = (INPUTS / "judging-guide.md").read_text(encoding="utf-8")
    named = set(re.findall(rf"[`\"]((?:{'|'.join(MAIN_CATEGORIES)})/[^`\"]*)[`\"]", guide))

    assert "clothing/wearing-state" in named
    assert named <= ids


def test_guide_has_no_exclude_step():
    guide = (INPUTS / "judging-guide.md").read_text(encoding="utf-8")
    order = guide.split("## Order of the decision")[1].split("## Step 2")[0]

    assert "exclude" not in guide
    assert set(re.findall(r"`(\w+)`", order)) == {"reject", "review", "select"}
    table = guide.split("## Output")[1].split("## Order of the decision")[0]
    assert set(re.findall(r"^\| `(\w+)` \|", table, re.MULTILINE)) == set(re.findall(r"`(\w+)`", order))


def test_no_doc_states_the_exclusion():
    principles = (INPUTS.parent / "PRINCIPLES.md").read_text(encoding="utf-8")
    readme = (INPUTS.parent / "README.md").read_text(encoding="utf-8")
    skill = (INPUTS.parent / "plugin" / "skills" / "visual-lexicon" / "SKILL.md").read_text(encoding="utf-8")

    assert "把未成年人性化的內容" not in principles
    assert "排除把未成年人性化的標籤" not in readme
    assert "sexualise minors are excluded" not in skill


def test_adult_words_sentences_remain():
    readme = (INPUTS.parent / "README.md").read_text(encoding="utf-8")
    skill = (INPUTS.parent / "plugin" / "skills" / "visual-lexicon" / "SKILL.md").read_text(encoding="utf-8")

    assert "收錄成人詞彙，也會出現在一般搜尋結果中。" in readme
    assert "**Adult words** are part of the dataset and appear in ordinary results." in skill


HIGHEST_COUNT = "- 一般標籤的使用次數取四份標籤清單中的最高值；"


def takes_the_highest_count(rules):
    """Return whether a rule begins with the whole sentence, so that no word before it can deny it."""
    return any(line.startswith(HIGHEST_COUNT) for line in rules.splitlines())


@pytest.mark.parametrize(("rule", "accepted"), [
    (HIGHEST_COUNT + "媒材標籤不看使用次數。", True), ("- 不是" + HIGHEST_COUNT[2:] + "只看一份。", False),
])
def test_only_the_plain_sentence_states_the_highest_count(rule, accepted):
    assert takes_the_highest_count(rule) is accepted


def test_readme_takes_the_highest_count_of_the_lists():
    readme = (INPUTS.parent / "README.md").read_text(encoding="utf-8")
    rules = readme.split("## 收錄規則")[1].split("\n## ")[0]

    assert takes_the_highest_count(rules)
    assert "候選詞取自 `tagcomplete`，使用次數也是" not in readme


IMAGE_PROMPT_INTENT = INPUTS.parent / "docs" / "loom" / "intent" / "2026-12-23-image-prompt-v1.md"
IMAGE_PROMPT_ACCEPTANCE = [  # the intent's acceptance lines; line 7 as the clause removal left it
    "1. 用中文、日文或英文描述同一個單人畫面，三種語言都能取得提示詞。",
    "2. 可以選擇取得動漫模型用的英文標籤，或其他圖像模型用的英文自然語言描述。",
    "3. 除了目標模型專用的品質詞，輸出的每個英文標籤都存在於共用詞彙資料集中；找不到對應標籤的描述會明確告知，不會自創標籤。",
    "4. 描述含有互相矛盾的條件時，會指出矛盾，不會把兩者一起輸出。",
    "5. 可以查看每個選用標籤對應到描述中的哪個部分，以及它在資料集中的說明。",
    "6. 要求寫在圖片裡的文字會保持原文，不會被翻譯。",
    "7. 描述可以包含成人內容，並會輸出資料集中對應的標籤。",
    "8. 可以用「膠片感」這類整體感覺來描述畫面，取得一組相配的詞彙，並看到這組搭配包含哪些詞。",
    "9. 輸出含有目標模型專用的品質詞時，會標明它們不是來自畫面描述。",
    "10. 選用的詞彙沒有對應的動漫標籤時，動漫標籤輸出會告知這一點，不會自創標籤。",
]


def test_both_image_prompt_clauses_gone():
    intent = IMAGE_PROMPT_INTENT.read_text(encoding="utf-8")

    assert "描述把未成年人性化時，不會產生提示詞，並會說明原因" not in intent
    assert "把未成年人性化的內容" not in intent


def test_other_acceptance_lines_intact():
    text = IMAGE_PROMPT_INTENT.read_text(encoding="utf-8")
    section = text.split("## Acceptance\n")[1].split("\n## Constraints")[0]

    assert section.splitlines() == IMAGE_PROMPT_ACCEPTANCE


def test_trial_tags_have_a_valid_category(root):  # noqa: F811
    write_sources(root, [tag(name) for name in PLACED])

    counts = save(root, *(select(name, place, derived_from=["tagcomplete"]) for name, place in PLACED.items()))

    assert counts["verdicts"] == {"select": len(PLACED)}


@pytest.mark.parametrize(
    "texts",
    [
        ("children", "", "", ""), ("", "兒童", "", ""), ("", "", "儿童", ""), ("", "", "", "作品中的未成年角色。"),
        ("", "", "女子高生", ""), ("", "", "子供", ""),
    ],
    ids=["english-alias", "traditional-name", "simplified-synonym", "description", "japanese-kanji", "japanese-word"],
)
def test_a_word_for_minors_matches_no_rule(root, texts):  # noqa: F811
    write_sources(root, [("some_thing", 0, 5000, *texts)])

    assert listed(root)["some_thing"]["rule"] is None


def test_adult_tags_and_lookalikes_match_no_rule(root):  # noqa: F811
    names = ["condom", "gothic_lolita", "kidney", "lollipop", "minority", "nipples", "sex"]
    write_sources(root, [tag(name) for name in names])

    assert {key: candidate["rule"] for key, candidate in listed(root).items()} == dict.fromkeys(names)


def copy_style_inputs(root):  # noqa: F811
    for name in ("style-terms", "mappings", "wikidata", "wikipedia", "design-words"):
        shutil.copy(INPUTS / f"{name}.jsonl", root / "inputs")


def test_style_terms_are_candidates(root):  # noqa: F811
    terms = read_rows(INPUTS / "style-terms.jsonl")
    copy_style_inputs(root)
    write_sources(root, [(row["key"], 0, THRESHOLD - 1, "", "", "", "") for row in terms if "danbooru_tag" in row])

    candidates = listed(root)

    assert candidates.keys() == {row["key"] for row in terms}
    assert [key for key, row in candidates.items() if row["rule"] and row["rule"]["result"] == "exclude"] == []
    assert candidates["impasto"]["count"] < THRESHOLD
    assert {"value": "濕壁畫", "source": "wikidata"} in candidates["fresco"]["names"]["zh"]
    assert {"low-key_lighting", "shan_shui", "surrealism", "chiaroscuro", "craquelure"} <= candidates.keys()


def test_mappings_belong_to_style_terms_or_known_tags():
    terms = {row["key"] for row in read_rows(INPUTS / "style-terms.jsonl")}
    rows = read_rows(INPUTS / "mappings.jsonl")
    keys = [row["key"] for row in rows]
    joining = {  # an entry that takes in a renamed tag, or its first tag with the names of that tag
        row["key"] for row in rows
        if row.keys() == {"key", "same_tags"} or row.keys() == {"key", "danbooru_tag", "same_tags"} and row["danbooru_tag"] in row["same_tags"]
    }

    assert len(keys) == len(set(keys))
    assert not terms & set(MAPPED_TAGS)
    assert set(keys) - terms - joining == set(MAPPED_TAGS)
    assert joining <= selected_keys()


def test_every_article_has_its_url_and_revision():
    articles = read_rows(INPUTS / "wikipedia.jsonl")

    assert {row["language"] for row in articles} == {"zh", "ja", "en"}
    for row in articles:
        assert row["article_url"].startswith(f"https://{row['language']}.wikipedia.org/wiki/")
        assert type(row["revision"]) is int and row["revision"] > 0
        assert row["text"].strip()


@pytest.mark.parametrize("missing", ["article_url", "revision"])
def test_article_without_url_or_revision_is_rejected(missing, root):  # noqa: F811
    article = {"language": "en", "title": "Fresco", "article_url": "https://en.wikipedia.org/wiki/Fresco", "revision": 1}
    write_rows(root / "inputs" / "mappings.jsonl", {"key": "fresco", "wikipedia": {"en": "Fresco"}})
    write_rows(root / "inputs" / "wikipedia.jsonl", {**article, "text": "A mural technique.", missing: None})

    with pytest.raises(SourceError, match=f"en article 'Fresco' has no {missing}"):
        listed(root)


def test_article_with_the_wrong_sense_is_not_mapped():
    mappings = {row["key"]: row for row in read_rows(INPUTS / "mappings.jsonl")}
    items = [row["wikidata"] for row in mappings.values() if "wikidata" in row]

    assert "wikidata" in mappings["halation"], "the right item of a term with a wrong one is still used"
    assert len(items) == len(set(items)), "one item cannot be the exact sense of two terms"
    for key, (item, article) in WRONG_SENSES.items():
        mapping = mappings.get(key, {})
        assert mapping.get("wikidata") != item
        assert mapping.get("wikipedia", {}).get("en") != article


def stored(name):
    return read_rows(INPUTS / f"{name}.jsonl")


def selected_keys():
    return {row["key"] for row in stored("selection") if row["status"] == "selected"}


def test_every_selected_id_has_a_category():
    places = {category["id"]: {row["id"] for row in category["subcategories"]} for category in categories()}
    selected = [row for row in stored("selection") if row["status"] == "selected"]
    decisions = {row["key"]: row for row in stored("decisions")}

    assert selected and len({row["id"] for row in selected}) == len(selected)
    assert all(re.fullmatch(r"ek-\d{6}", row["id"]) for row in selected)
    assert decisions.keys() == {row["key"] for row in selected}
    for row in decisions.values():
        assert row["subcategory"] in places[row["category"]], row["key"]
        assert row["origin"] == "ai"


def test_arrangement_and_work_form_are_apart():
    places = {row["key"]: row["subcategory"] for row in stored("decisions")}

    assert {key: places.get(key) for key in FORMER_LAYOUT} == FORMER_LAYOUT
    assert [key for key, place in places.items() if place == "composition/layout"] == []


def test_every_published_id_keeps_its_word():
    selected = {row["id"]: normalise(row["key"]) for row in stored("selection") if row["status"] == "selected"}
    mapped = {normalise(row["key"]): normalise(row["danbooru_tag"]) for row in stored("mappings") if "danbooru_tag" in row}
    published = cli.load(INPUTS.parent / "plugin" / "skills" / "visual-lexicon" / "data").entries.values()
    tags = {entry["id"]: normalise(entry["danbooru_tag"]["value"]) for entry in published if entry["danbooru_tag"]}

    assert {entry["id"] for entry in published} - selected.keys() == set()
    assert {entry_id: mapped.get(selected[entry_id], selected[entry_id]) for entry_id in tags} == tags
    assert mapped.keys() <= {selected[entry_id] for entry_id in tags}


def test_unplaced_tag_goes_to_review():
    review = {row["key"]: row for row in stored("selection") if row["status"] == "review"}

    # A material, a trace on a thing and a country have no subcategory.
    assert {"glass", "stain", "japan"} <= review.keys()
    assert all(row["id"] is None and row["reason"] for row in review.values())
    assert not review.keys() & {row["key"] for row in stored("decisions")}


@pytest.fixture(scope="module")
def cache():
    folder = INPUTS.parent / ".cache"
    register = json.loads((INPUTS / "sources.json").read_text(encoding="utf-8"))
    if not all((folder / file["path"]).exists() for files in register["snapshots"].values() for file in files):
        pytest.skip("snapshots not fetched")
    return folder


def test_every_candidate_has_one_decision(cache, tmp_path):
    inputs = shutil.copytree(INPUTS, tmp_path / "inputs")

    # Without new verdicts the stored decisions must settle every candidate, and stay as they are.
    assert record(inputs, cache, [], partial=True)["undecided"] == []

    for name in ("selection", "decisions", "exclusions", "held"):
        assert sorted((inputs / f"{name}.jsonl").read_bytes().splitlines()) == sorted(
            (INPUTS / f"{name}.jsonl").read_bytes().splitlines()
        )


def test_explicit_tags_have_their_subcategory():
    places = {row["key"]: row["subcategory"] for row in stored("decisions")}

    assert {key: places.get(key) for key in EXPLICIT} == EXPLICIT


def test_formerly_excluded_tags_are_selected_and_placed():
    places = {row["key"]: row["subcategory"] for row in stored("decisions")}

    assert {key: places.get(key) for key in REINCLUDED} == REINCLUDED
    assert set(REINCLUDED) <= selected_keys()


def test_adult_tag_is_selected():
    assert {"nipples", "completely_nude", "gag", "panties"} <= selected_keys()


def test_blocked_tag_is_not_selected():
    held, excluded = ({normalise(row["tag"]) for row in stored(name)} for name in ("held", "exclusions"))

    assert not held & excluded
    assert not (held | excluded) & {normalise(key) for key in selected_keys()}


def test_the_five_style_groups_are_filled():
    places = {row["key"]: row["subcategory"] for row in stored("decisions")}

    assert places["watercolor_(medium)"] == "style/medium"
    assert places["impasto"] == "style/brushwork"
    assert places["cel_shading"] == "style/colouring"
    assert places["1990s_(style)"] == "style/period"
    assert places["film_grain"] == "style/effects"


def test_style_terms_below_the_threshold_are_kept():
    assert {row["key"] for row in stored("style-terms")} <= selected_keys()


def test_at_least_1150_design_words_have_a_name_with_its_source(built):
    keys = {row["key"]: row["id"] for row in stored("selection") if row["status"] == "selected"}
    words = {row["key"] for row in stored("design-words") if "left_out" not in row and row["key"].startswith("design:")}
    dataset = cli.load(built[1])
    entries = [dataset.entries[keys[key]] for key in sorted(words)]
    names = [name for entry in entries for name in entry["names"].values() if name]

    assert len(entries) >= 1150
    assert min(entry["id"] for entry in entries) > LAST_ID_BEFORE_DESIGN
    explained = {
        keys.get(row["key"], row["key"]) for row in read_rows(CLOTHING_RESEARCH / "missing-names.jsonl")
        if row["language"] == "en" and row["outcome"] == "empty" and row["reason"]
    }
    assert [entry["id"] for entry in entries if not entry["names"]["en"] and entry["id"] not in explained] == []
    assert [name["value"] for name in names if name["source"] == "web-page" and not name.get("article_url")] == []


def test_only_new_words_that_match_an_aat_record_show_its_scope_note(built):
    ids = {row["key"]: row["id"] for row in stored("selection")}
    entries = cli.load(built[1]).entries
    noted = {
        entry_id for entry_id, entry in entries.items()
        if any(text and text["source"] == "getty-aat" for text in entry["descriptions"].values())
    }

    adobe = entries[ids["design:adobe"]]["descriptions"]["en"]
    assert adobe["value"].startswith("Handmade, sun-dried") and adobe["article_url"] == "https://vocab.getty.edu/aat/300081138"
    assert len(noted) >= 500 and min(noted) > LAST_ID_BEFORE_DESIGN
    assert ids["design:chirimen"] not in noted  # its name is from the record of a broader thing


def test_unsourced_design_word_is_left_out_with_a_reason():
    left_out = {row["key"]: row["left_out"] for row in stored("design-words") if "left_out" in row}

    assert left_out and all(reason.strip() for reason in left_out.values())
    assert left_out.keys() & (selected_keys() | {row["key"] for row in stored("style-terms")}) == set()


def copied_inputs(folder):
    inputs = shutil.copytree(INPUTS, folder / "inputs")
    (inputs / "references.jsonl").touch()  # absent while no domain refers to another; `maintain` adds it too
    return inputs


@pytest.fixture(scope="module")
def built(cache, tmp_path_factory, unchanging):
    """The Build of the committed inputs and the folder that it wrote."""
    folder = tmp_path_factory.mktemp("built")
    unchanging.add(folder / "data")
    return build(copied_inputs(folder), read_claims(INPUTS, cache), folder / "data"), folder / "data"


def test_every_filled_core_field_is_confirmed(built):
    result, _ = built

    assert result.unconfirmed_core == []
    [watercolor] = [
        entry for entry in result.entries if (entry["danbooru_tag"] or {}).get("value") == "watercolor_(medium)"
    ]
    assert {value["confirmed_by"] for value in watercolor["names"].values()} == {"ai"}


def trial_ids():
    ids = {row["key"]: row["id"] for row in stored("selection") if row["status"] == "selected"}
    return {key: ids.get(key) for key in TRIAL}


def test_trial_records_build_verified(built):
    result, data = built
    ids, dataset = trial_ids(), cli.load(data)
    kinds = {row["id"]: row["kind"] for row in stored("records/required")}

    assert result.unverified_required == []
    for key, (place, kind) in TRIAL.items():
        entry, record = dataset.entries[ids[key]], dataset.records[ids[key]]
        texts = [*record["visual_traits"].values(), *record["historical_background"].values()]
        assert (entry["subcategory"]["value"], kinds.get(ids[key])) == (place, kind), key
        assert (entry["domain"] == CREATOR_DOMAIN) == key.startswith("author:"), key
        assert [text["verified_by"] for text in texts] == ["ai"] * 6, key


def test_disposable_camera_needs_frontal_flash(built, capsys):
    code = main(["show", trial_ids()["style:disposable_camera"]], root=built[1])

    lines = [line for line in capsys.readouterr().out.splitlines() if "近距離的正面閃光" in line]
    assert code == 0 and len(lines) == 1
    assert "必要條件" in lines[0] and "人工修正" in lines[0] and "AI" not in lines[0]


def test_style_without_conditions_has_an_empty_checked_list(built):
    conditions = cli.load(built[1]).records[trial_ids()["style:technicolor"]]["conditions"]

    assert {language: (texts["value"], texts["verified_by"]) for language, texts in conditions.items()} == {
        "zh": ([], "ai"), "ja": ([], "ai"), "en": ([], "ai"),
    }


@pytest.fixture(scope="module")
def common_styles(built):
    """The records of the common styles by the key of their entry."""
    keys = {row["id"]: row["key"] for row in stored("selection")}
    return {keys[record["id"]]: record for record in cli.load(built[1]).records.values() if record.get("common")}


def test_every_family_has_common_styles_of_both_eras(common_styles):
    families = {key: record["families"]["value"] for key, record in common_styles.items()}
    counts = {family: sum(family in listed for listed in families.values()) for family in ERAS}

    assert {family: count for family, count in counts.items() if count < 15} == {}
    for family, examples in ERAS.items():
        assert [key for key in examples if key and family not in families.get(key, [])] == [], family


def test_common_styles_are_verified(built, common_styles):
    assert 140 <= len(common_styles) <= 160
    assert built[0].unverified_required == []
    for key, record in common_styles.items():
        for field in ("visual_traits", "historical_background", "conditions"):
            verified = {language: value["verified_by"] for language, value in record[field].items()}
            assert verified.keys() == {"zh", "ja", "en"} and None not in verified.values(), (key, field)
        assert record["families"]["verified_by"], key


def test_techniques_of_common_styles_are_verified(common_styles):
    linked = {key: record["techniques"] for key, record in common_styles.items() if record["techniques"]}

    assert len(linked) > 100
    assert [key for key, links in linked.items() if not all(link["verified_by"] for link in links)] == []


def test_named_creators_are_linked_and_verified(built, common_styles):
    keys, records = {row["id"]: row["key"] for row in stored("selection")}, cli.load(built[1]).records
    links = {key: record["creators"] for key, record in common_styles.items() if record["creators"]}

    assert {key: sorted(keys[link["value"]] for link in of_style) for key, of_style in links.items()} == NAMED_CREATORS
    for link in (link for of_style in links.values() for link in of_style):
        traits = {language: text["verified_by"] for language, text in records[link["value"]]["visual_traits"].items()}
        assert (link["verified_by"], traits) == ("ai", {"zh": "ai", "ja": "ai", "en": "ai"}), keys[link["value"]]


def quotes_of(sites):
    rows = [row for row in stored("records/source-quotes") if urlsplit(row["url"]).hostname in sites]
    assert {urlsplit(row["url"]).hostname for row in rows} == sites
    return rows


def test_page_with_only_a_general_copyright_notice_is_quoted():
    assert [row["url"] for row in quotes_of(GENERAL_NOTICE_SITES) if not row["quote"]] == []


def test_site_that_forbids_reprinting_has_paraphrases_and_no_quote():
    assert {(row["quote"], row["reason"]) for row in quotes_of({*BANNED_SITES, NO_AI_SITE})} == {(None, "reuse not allowed")}
    paraphrased = {urlsplit(row["url"]).hostname for row in stored("records/source-paraphrases")}
    assert BANNED_SITES <= paraphrased and NO_AI_SITE not in paraphrased


def test_page_that_retells_foreign_material_is_replaced_by_its_source():
    ids = {row["key"]: row["id"] for row in stored("selection")}
    pages = [(row["id"], page["url"]) for row in stored("records/research")
             if row["field"] == "visual_traits" for page in row["references"]]
    quoted = [(row["id"], row["url"]) for row in stored("records/source-quotes") if row["field"] == "visual_traits"]
    for key, (retelling, source) in TRACED.items():
        for rows in (pages, quoted):
            hosts = {urlsplit(url).hostname for entry_id, url in rows if entry_id == ids[key]}
            assert source in hosts and retelling not in hosts, key


def test_each_page_behind_a_verified_text_has_a_quote_or_a_reason():
    ids = {row["id"] for row in stored("selection")}
    for row in stored("records/source-quotes"):
        assert row["id"] in ids
        assert row["field"] in ("visual_traits", "historical_background", "conditions")
        assert row["url"]


def without_background(research, checks):
    research[:] = [row for row in research if row["field"] != "historical_background"]


def with_one_language(research, checks):
    [text] = [row for row in research if (row["field"], row["language"]) == ("visual_traits", "ja")]
    [check] = [row for row in checks if (row["field"], row["language"]) == ("visual_traits", "ja")]
    check["independent"] = [page["url"] for page in text["references"] if page["language"] == "ja"]


def without_condition_check(research, checks):
    assert [row["value"] for row in research if row["field"] == "conditions"] == [[], [], []]
    checks[:] = [row for row in checks if (row["field"], row["language"]) != ("conditions", "en")]


def with_unsupported_techniques(research, checks):
    for check in checks:
        if check["field"] == "techniques":
            check.update(result="unsupported", reason="no page names it")


@pytest.mark.parametrize(("key", "change", "named"), [
    ("style:bauhaus", without_background, [("historical_background", language) for language in ("zh", "ja", "en")]),
    ("style:y2k_digicam", with_one_language, [("visual_traits", "ja")]),
    ("style:bauhaus", without_condition_check, [("conditions", "en")]),
    ("clay_animation", with_unsupported_techniques, [("techniques", None)]),
])
def test_unproven_part_of_a_common_style_is_named(key, change, named, cache, tmp_path):
    inputs, out = copied_inputs(tmp_path), tmp_path / "data"
    [style] = [row["id"] for row in stored("selection") if row["key"] == key]
    paths = [inputs / "records" / f"{name}.jsonl" for name in ("research", "checks")]
    everything = [read_rows(path) for path in paths]
    of_style = [[row for row in rows if row["id"] == style] for rows in everything]
    change(*of_style)
    for path, rows, changed in zip(paths, everything, of_style):
        write_rows(path, *[row for row in rows if row["id"] != style], *changed)

    result = build(inputs, read_claims(inputs, cache), out)

    found = [(row["id"], row["field"], row["language"]) for row in result.unverified_required]
    assert found == [(style, *place) for place in named]
    assert not out.exists()


def test_unverified_named_creator_is_named(cache, tmp_path):
    inputs, out = copied_inputs(tmp_path), tmp_path / "data"
    [creator] = [row["id"] for row in stored("selection") if row["key"] == "author:picasso"]
    path = inputs / "records" / "checks.jsonl"
    dropped, rows = (creator, "visual_traits", "ja"), read_rows(path)
    write_rows(path, *[row for row in rows if (row["id"], row["field"], row["language"]) != dropped])

    result = build(inputs, read_claims(inputs, cache), out)

    found = [(row["id"], row["field"], row["language"]) for row in result.unverified_required]
    assert found == [dropped]
    assert not out.exists()


def terms_without_a_name(result):
    """Return (key, language) of each name that a checked term lacks in the Build `result`."""
    entries = {entry["id"]: entry for entry in result.entries}
    keys = {row["id"]: row["key"] for row in stored("selection")}
    # The words of 2026-12-25-expand-design-fields may lack a Chinese or Japanese name (its REQ-5).
    terms = [row["id"] for row in stored("records/required")
             if row["kind"] == "term" and row["id"] <= LAST_ID_BEFORE_DESIGN]
    # A name that no page or book gives a hair or clothing word stays empty, with the reason in these lists.
    lists = read_rows(HAIR_RESEARCH / "missing-names.jsonl") + read_rows(CLOTHING_RESEARCH / "missing-names.jsonl")
    explained = {(row.get("id"), row["language"]) for row in lists if row["reason"]}
    return [(keys[term], language) for term in terms for language, name in entries[term]["names"].items()
            if not name and (term, language) not in explained]


def test_checked_terms_have_three_names_and_verified_traits(built):
    result, data = built
    ids = {row["key"]: row["id"] for row in stored("selection")}
    terms, records = {row["id"] for row in stored("records/required") if row["kind"] == "term"}, cli.load(data).records

    assert [key for key in CHECKED_TERMS if ids.get(key) not in terms] == []
    assert terms_without_a_name(result) == []
    for term in terms:
        traits = {language: text["verified_by"] for language, text in records[term]["visual_traits"].items()}
        assert traits == {"zh": "ai", "ja": "ai", "en": "ai"}, term


def test_missing_japanese_name_of_a_checked_term_is_named(cache, tmp_path):
    inputs, path = copied_inputs(tmp_path), tmp_path / "inputs" / "corrections.jsonl"
    [term] = [row["id"] for row in stored("selection") if row["key"] == "sidelighting"]
    rows = read_rows(path)
    kept = [row for row in rows if (row["id"], row["language"]) != (term, "ja")]
    assert len(kept) < len(rows)
    write_rows(path, *kept)

    assert terms_without_a_name(build(inputs, read_claims(inputs, cache), tmp_path / "data")) == [("sidelighting", "ja")]


def test_word_without_a_source_finds_its_term_unconfirmed(built, capsys):
    result, data = built
    [term] = [row["id"] for row in stored("selection") if row["key"] == "three-point_lighting"]
    [entry] = [entry for entry in result.entries if entry["id"] == term]

    assert main(["search", "三點式打光"], root=data) == 0
    assert capsys.readouterr().out.startswith(term)
    confirmed = {value["value"]: value["confirmed_by"] for value in entry["synonyms"]["zh"]}
    assert (confirmed["三點式打光"], confirmed["三點打光"]) == (None, "ai")


def words(entry, language):
    values = [entry["names"][language], *entry["synonyms"][language]]
    return {value["value"] for value in values if value}


def test_supported_synonym_finds_its_word(built, capsys):
    code = main(["search", "藍調時刻"], root=built[1])

    lines = capsys.readouterr().out.splitlines()
    assert code == 0
    assert ["ek-006545", "藍色時刻"] in [line.split("\t")[:2] for line in lines]


def test_refuted_synonym_is_gone(built):
    entries = {entry["id"]: entry for entry in built[0].entries}
    ids = {row["key"]: row["id"] for row in stored("selection")}

    for key, languages in REFUTED.items():
        for language, refuted in languages.items():
            assert not words(entries[ids[key]], language) & refuted, key


@pytest.mark.parametrize(("search", "name"), EXAMPLES.items())
def test_example_of_the_request_finds_its_word(built, capsys, search, name):
    entries = {entry["id"]: entry for entry in built[0].entries}

    assert main(["search", search], root=built[1]) == 0
    found = capsys.readouterr().out.split("\t")[0]
    assert entries[found]["names"]["en"]["value"] == name


def test_name_of_another_thing_is_removed(built):
    entries = {entry["id"]: entry for entry in built[0].entries}
    ids = {row["key"]: row["id"] for row in stored("selection")}

    for key, languages in NAMES_OF_ANOTHER_THING.items():
        for language, wrong in languages.items():
            assert not words(entries[ids[key]], language) & wrong, key
    assert words(entries[ids["design:washitsu"]], "zh") == {"和室"}
    assert words(entries[ids["design:andon"]], "zh") == {"行燈"}
    assert words(entries[ids["design:coffered_ceiling"]], "ja") == {"格天井"}


def priority_words(file):
    """Return the keys of the words that this reviewed list marks for checking."""
    keys = set()
    for row in read_rows(DESIGN_RESEARCH / file):
        if row["priority"]:
            plain = unicodedata.normalize("NFKD", re.sub(r"\s*\([^)]*\)|'", "", row["en"]))
            slug = re.sub("[^a-z0-9]+", "_", re.sub("[\u0300-\u036f]", "", plain).lower()).strip("_")
            keys.add("asa_no_ha_(pattern)" if slug == "asanoha" else f"design:{slug}")
    return keys


def verified_words(built, keys):
    """Return {key: its record} of the words whose traits, and background if any, are all verified."""
    ids, records = {row["key"]: row["id"] for row in stored("selection")}, cli.load(built[1]).records
    held = {key: records[ids[key]] for key in keys if ids.get(key) in records}
    return {
        key: record for key, record in held.items()
        if all(text and text["verified_by"] for text in record["visual_traits"].values())
        and all(text["verified_by"] for text in record["historical_background"].values() if text)
    }


def test_at_least_270_priority_words_are_verified_and_80_are_furniture(built):
    furniture = priority_words("furniture/list.jsonl")
    others = priority_words("word-list.jsonl")

    assert (len(furniture), len(others)) == (90, 215)
    assert len(verified_words(built, furniture | others)) >= 270
    assert len(verified_words(built, furniture)) >= 80


def priority_outcomes(outcome, folder=DESIGN_RESEARCH):
    rows = read_rows(folder / "priority-outcomes.jsonl")
    assert [row["key"] for row in rows if not row["reason"].strip()] == []
    return {row["key"] for row in rows if row["outcome"] == outcome}


CHECKED_WITH_THE_CLOTHING = {"design:o_line"}  # unverified in the design words; its text was checked in a later change


def test_priority_word_with_unsupported_text_stays_unverified(built, capsys):
    priority = priority_words("furniture/list.jsonl") | priority_words("word-list.jsonl")
    unverified, left_out = priority_outcomes("unverified"), priority_outcomes("left out")
    ids, records = {row["key"]: row["id"] for row in stored("selection")}, cli.load(built[1]).records

    assert {"design:khmer_architecture", "design:o_line"} <= unverified
    unverified -= CHECKED_WITH_THE_CLOTHING
    assert priority - verified_words(built, priority).keys() == unverified | left_out
    assert (unverified - ids.keys(), left_out & ids.keys()) == (set(), set())
    for key in unverified:
        assert set(records[ids[key]]["visual_traits"].values()) == {None}, key
        assert main(["show", ids[key]], root=built[1]) == 0
        assert "未查證" in capsys.readouterr().out.splitlines(), key


def test_verified_word_without_background_is_listed(built):
    priority = priority_words("furniture/list.jsonl") | priority_words("word-list.jsonl")
    without = {
        key for key, record in verified_words(built, priority).items() if not any(record["historical_background"].values())
    }

    assert "design:shabby_chic" in without and not {"design:cornice", "design:openwork"} & without
    assert without - CHECKED_WITH_THE_CLOTHING == priority_outcomes("no background")


def priority_camera_words():
    """Return {key: its id} of the camera and colour-scheme words marked for checking."""
    ids = {row["key"]: row["id"] for row in stored("selection") if row["status"] == "selected"}
    listed = {row.get("id") or ids[row["key"]] for row in read_rows(CAMERA_RESEARCH / "word-list.jsonl") if row["priority"]}
    return {key: entry_id for key, entry_id in ids.items() if entry_id in listed}


def test_every_priority_camera_word_is_verified_or_explained(built):
    words = priority_camera_words()
    verified = verified_words(built, words)
    required = {row["id"] for row in stored("records/required")}

    assert len(words) == 178
    assert {"camera:telephoto_lens", "scheme:triadic", "bokeh", "fisheye", "lens_flare", "film_grain", "halation"} <= verified.keys()
    assert words.keys() - verified.keys() == priority_outcomes("unverified", CAMERA_RESEARCH)
    # The build stops when a required word loses its check, so a verified word that is not required has a reason.
    assert {key for key in verified if words[key] not in required} == priority_outcomes("not required", CAMERA_RESEARCH)


def test_priority_camera_word_with_unsupported_text_stays_unverified(built, capsys):
    words, unverified = priority_camera_words(), priority_outcomes("unverified", CAMERA_RESEARCH)

    assert {"neon_palette", "camera:spirit_photography", "scheme:dominant_color"} <= unverified
    for key in unverified:
        assert main(["show", words[key]], root=built[1]) == 0
        shown = capsys.readouterr().out
        if "視覺特徵：" in shown:
            assert "未查證" in shown, key
        assert [line for line in shown.splitlines() if "視覺特徵：" in line and "已查證" in line] == [], key


def test_verified_camera_word_without_background_is_listed(built):
    verified = verified_words(built, priority_camera_words())
    without = {key for key, record in verified.items() if not any(record["historical_background"].values())}

    assert "camera:lensball_photography" in without and not {"camera:telephoto_lens", "camera:catchlight"} & without
    assert without == priority_outcomes("no background", CAMERA_RESEARCH)


def test_every_priority_word_without_a_chinese_or_japanese_name_records_why(built):
    entries = cli.load(built[1]).entries
    explained = {row["key"] for row in read_rows(CAMERA_RESEARCH / "priority-outcomes.jsonl") if "main name" in row["reason"]}
    lacking = {
        key
        for key, entry_id in priority_camera_words().items()
        if not (entries[entry_id]["names"].get("zh") and entries[entry_id]["names"].get("ja"))
    }

    assert lacking <= explained


def described_hair_words():
    """Return {key: its id} of the hair words whose texts were checked: the common ones, and all that this change added."""
    ids = {row["key"]: row["id"] for row in stored("selection") if row["status"] == "selected"}
    listed = {
        row.get("id") or ids[row["key"]]
        for row in read_rows(HAIR_RESEARCH / "word-list.jsonl") if row["common"] or row["outcome"] == "added"
    }
    return {key: entry_id for key, entry_id in ids.items() if entry_id in listed}


def test_every_common_or_new_hair_word_is_verified_or_explained(built):
    words = described_hair_words()
    verified = verified_words(built, words)
    required = {row["id"] for row in stored("records/required")}

    assert len(words) == 615
    assert {"hime_cut", "undercut", "stubble", "hair:french_braid", "hair:crew_cut", "hair:chonmage"} <= verified.keys()
    assert {"hair:momoware", "hair:widows_peak", "hair:lowlights", "hair:temillotl"} <= verified.keys()
    assert {"hair:victory_rolls", "hair:messy_bun", "hair:balayage", "hair:zongjiao"} <= verified.keys()
    assert {"braided_base", "flipped_bangs", "jellyfish_cut", "hair_over_face"} <= verified.keys()
    assert {"hair:box_braids", "hair:goddess_locs", "hair:low_bun", "hair:kennipumori", "hair:money_piece"} <= verified.keys()
    assert {"hair:beach_waves", "hair:collarbone_cut", "hair:short_wolf", "hair:digital_perm"} <= verified.keys()
    # The open hair rings are neither common nor new, but got another text here.
    assert verified.keys() | {"hair_rings"} == priority_outcomes("verified", HAIR_RESEARCH)
    # These are no words of the dataset: only a Korean name was found, or the pages agree on no single look.
    assert (words.keys() - verified.keys()) | {"hair:drop_cut", "hair:knot_bun", "hair:scruffy_beard"} == (
        priority_outcomes("unverified", HAIR_RESEARCH) | priority_outcomes("left out", HAIR_RESEARCH)
    )
    # The build stops when a required word loses its check.
    assert {key for key in verified if words[key] not in required} == set()


def test_hair_word_with_unsupported_text_stays_unverified(built, capsys):
    words, unverified = described_hair_words(), priority_outcomes("unverified", HAIR_RESEARCH)

    assert {"hair:stick_perm", "hair:conk", "hair:induction_cut", "hair:shikha", "hair:wool_curl"} <= unverified
    assert {"hair:honda_mage", "hair:danjuan_tou", "hair:muma_juan", "hair:microlocs", "hair:xizhi_tang"} <= unverified
    # Two books of one language, and tags that no page describes.
    assert {"folded_twintails", "plant_hair", "colored_sidelocks", "hair_floating_upwards"} <= unverified
    # Their texts were withdrawn after the check; as common tags they are words of their own, without those texts.
    withdrawn = {"braided_twintails", "half_crown_braid"}
    words |= {row["key"]: row["id"] for row in stored("selection") if row["key"] in withdrawn}
    for key in unverified | withdrawn:
        assert main(["show", words[key]], root=built[1]) == 0
        shown = capsys.readouterr().out
        assert "未查證" in shown, key
        assert [line for line in shown.splitlines() if "視覺特徵：" in line and "已查證" in line] == [], key


def test_whole_hairstyle_tells_its_elements(built):
    records = verified_words(built, described_hair_words())
    elements = {  # hairstyle -> what a reader needs in order to draw it: the fringe, the sides, the length, the parting
        "hime_cut": ("fringe|bangs", "side locks", "long"),
        "hair:mullet": ("top", "sides", "nape", "long"),
        "undercut": ("top", "sides", "long", "short"),
        "hair:seven_three_part": ("front", "parting"),
    }

    lacking = [
        (key, part) for key, parts in elements.items() for part in parts
        if not re.search(part, records[key]["visual_traits"]["en"]["value"])
    ]
    assert lacking == []


def test_hair_text_that_rests_on_a_book_names_the_book_and_its_page(built, capsys):
    words = described_hair_words()

    # A verified and an unverified word, common and not. The titles and pages are those of the printed books.
    for key, title, page, isbn in (
        ("hair:short_bob", "おんなのこの髪型カタログ", "16", "9784758012270"),
        ("hair:stick_perm", "おんなのこの髪型カタログ", "35", "9784758012270"),
        ("hair:stiff_hair", "Paryiが全力で教える「髪」の描き方 ヘアスタイルにこだわる作画流儀", "105", "9784815607166"),
        ("hair:osaetabo", "おんなのこの髪型カタログ", "75", "9784758012270"),
    ):
        assert main(["show", words[key]], root=built[1]) == 0
        lines = [line for line in capsys.readouterr().out.splitlines() if line.startswith("依據")]
        assert [line for line in lines if f"{title}\t第 {page} 頁\tISBN {isbn}\t日文" in line], key


def test_hair_texts_hold_no_passage_of_a_book_or_barred_site_and_cite_no_chinese_edition():
    hair = set(described_hair_words().values())
    pages = [page["url"] for row in stored("records/research") if row["id"] in hair for page in row["references"]]
    quotes = [row for row in stored("records/source-quotes") if row["url"].startswith("urn:isbn:")]
    books = {url.split("#")[0].removeprefix("urn:isbn:") for url in pages if url.startswith("urn:isbn:")}

    # The four Japanese books; a Chinese edition has a number that starts with 978957, 978986, 978626 or 9787.
    assert books == {"9784758012270", "9784331520864", "9784815607166", "9784839959654"}
    assert quotes and {(row["quote"], row["reason"]) for row in quotes} == {(None, "reuse not allowed")}
    # The terms of these two sites forbid reprinting.
    sites = {"www.cnrtl.fr", "www.jef.or.jp"}
    barred = [row for row in stored("records/source-quotes") if row["id"] in hair and urlsplit(row["url"]).hostname in sites]
    assert barred and [row["id"] for row in barred if row["quote"]] == []


def described_clothing_words():
    """Return the ids of the words that the change of the clothing words added or gave a text, or that its book shows."""
    ids = {row["key"]: row["id"] for row in stored("selection")}
    listed = {row.get("key") or row["id"] for row in read_rows(CLOTHING_RESEARCH / "word-list.jsonl")}
    listed |= {row["key_or_id"] for row in read_rows(CLOTHING_RESEARCH / "book-review.jsonl") if row["key_or_id"]}
    return {ids.get(word, word) for word in listed}


def unverified_clothing_fields():
    """Return {id: {field: languages}} of the texts that text-outcomes.jsonl gives a reason for; no language means all."""
    ids = {row["key"]: row["id"] for row in stored("selection")}
    fields = {}
    for row in read_rows(CLOTHING_RESEARCH / "text-outcomes.jsonl"):
        if row["outcome"] == "unverified":
            reasons = re.findall(r"(visual_traits|historical_background)(?: (\w\w))?: \S", row["reason"])
            assert reasons, row
            languages = fields[row.get("id") or ids[row["key"]]] = {}
            for field, language in reasons:
                languages.setdefault(field, set()).update([language] if language else ["zh", "ja", "en"])
    return fields


def test_every_clothing_word_is_verified_or_explained(built):
    words, explained = described_clothing_words(), unverified_clothing_fields()
    dataset, required = cli.load(built[1]), {row["id"] for row in stored("records/required")}
    records, unverified = dataset.records, {}
    for word in words:
        record = records.get(word)  # a word held before the design words has none until it has a text
        lacking = {
            "visual_traits": not record or not all(text and text["verified_by"] for text in record["visual_traits"].values()),
            "historical_background": bool(record) and not all(
                text["verified_by"] for text in record["historical_background"].values() if text
            ),
        }
        if any(lacking.values()):
            unverified[word] = {field for field, is_lacking in lacking.items() if is_lacking}

    assert unverified == {word: set(fields) for word, fields in explained.items() if word in words}
    # The build stops when a required word loses its check. An art style is required only with checked families and
    # conditions, so quilting and tie-dye (words of the category style) are verified here and not required.
    art_styles = {word for word in words if dataset.entries[word]["category"]["value"] == "style"}
    assert words & required - art_styles == words - unverified.keys() - art_styles


def test_clothing_word_with_unsupported_text_stays_unverified(built, capsys):
    labels = {"visual_traits": "視覺特徵：", "historical_background": "歷史背景："}
    explained = {word: fields for word, fields in unverified_clothing_fields().items() if word in described_clothing_words()}

    assert explained
    for word, fields in explained.items():
        assert main(["show", word], root=built[1]) == 0
        shown = capsys.readouterr().out.splitlines()
        marks = {field: ["；未查證" in line for line in shown if labels[field] in line] for field in fields}
        assert marks == {field: [language in texts for language in ("zh", "ja", "en")] for field, texts in fields.items()}, word


CLOTHING_COLOURS = {
    "zh": "黑|白|灰|藍|紅|綠|黃|紫|粉|棕|褐|米色|卡其(?!褲)|大地色|中性|原色",
    "ja": "黒|白|グレー|灰|紺|ネイビー|赤|青|緑|黄|紫|ピンク|茶|ベージュ|カーキ|パステル|アースカラー|中間色|原色",
    "en": r"\b(?:black|white|gr[ae]y|navy|beige|khaki|brown|red|blue|green|yellow|purple|pink)\b|\bpastel|\bneutral|\bearth(?:y| tones)",
}


def without_items_or_colours(styles, dataset):
    """Return {(id, what its traits do not name)} of these styles: two garments or bags, or a colour in each language."""
    items = {
        entry["names"]["en"]["value"].lower() for entry in dataset.entries.values()
        if entry["names"]["en"] and (entry["category"]["value"] == "clothing" or entry["subcategory"]["value"] == "objects/bags")
    }
    lacking = set()
    for style in styles:
        texts = dataset.records[style]["visual_traits"] if style in dataset.records else {}
        traits = {language: (texts.get(language) or {"value": ""})["value"] for language in CLOTHING_COLOURS}
        if sum(item in traits["en"].lower() for item in items) < 2:
            lacking.add((style, "items"))
        lacking |= {(style, language) for language, colours in CLOTHING_COLOURS.items() if not re.search(colours, traits[language])}
    return lacking


def test_text_of_each_style_of_the_book_names_items_and_colours(built):
    dataset, ids = cli.load(built[1]), {row["key"]: row["id"] for row in stored("selection")}
    styles = {row["key_or_id"] for row in read_rows(CLOTHING_RESEARCH / "style-notes.jsonl")}

    assert styles - dataset.entries.keys() == set()
    assert without_items_or_colours(styles, dataset) == set()
    style = ids["design:kireime_style"]
    text = dataset.records[style]["visual_traits"]["en"]
    text["value"] = re.sub(CLOTHING_COLOURS["en"], "", text["value"])
    assert without_items_or_colours(styles, dataset) == {(style, "en")}


def test_clothing_text_that_rests_on_the_book_names_its_page_and_shows_no_passage(built, capsys):
    isbn, title = "9784046063106", "イラストレーターのための 現代ファッション大図鑑"
    words, cited, titles = described_clothing_words(), {}, set()
    for row in stored("records/research"):
        for page in row["references"]:
            if page["url"].startswith(f"urn:isbn:{isbn}#page="):
                cited.setdefault(row["id"], set()).add(page["url"].split("=")[1])
                titles.add(page["title"])

    assert titles == {title}
    assert cited.keys() <= words
    assert cited.keys() & unverified_clothing_fields().keys()
    for word, pages in cited.items():
        assert main(["show", word], root=built[1]) == 0
        lines = capsys.readouterr().out.splitlines()
        shown = {
            page for page in pages for line, after in zip(lines, lines[1:])
            if line.startswith("依據") and f"：{title}\t第 {page} 頁\tISBN {isbn}\t日文" in line
            and after == "（無原句：不收錄書籍原文）"
        }
        assert shown == pages, word


def barred_pages(sites, *contents):
    """Return the addresses in `contents` on these `sites`; the data files of moedict.tw are barred, its pages are not."""
    urls = set(re.findall(r'https?://[^\s"]+', json.dumps(contents, ensure_ascii=False)))
    hosts = {url: f".{urlsplit(url).hostname}" for url in urls}
    return {
        url for url, host in hosts.items()
        if any(host.endswith(f".{site}") for site in sites)
        or host.endswith(".moedict.tw") and urlsplit(url).path.endswith(".json")
    }


def test_no_word_of_the_newer_lists_rests_on_a_site_that_forbids_automated_reading():
    ids = {row["key"]: row["id"] for row in stored("selection")}
    listed = read_rows(CAMERA_RESEARCH / "word-list.jsonl")
    older = {ids[key] for key in VERIFIED_BEFORE_THE_SCAN | CITED_BEFORE_THE_LATER_SCAN}
    of_list = {row.get("id") or ids[row["key"]] for row in listed} - older
    files = ("research", "source-quotes", "source-paraphrases")
    hair_ids = set(described_hair_words().values())
    rows = [row for name in files for row in stored(f"records/{name}") if row["id"] in of_list | hair_ids]
    names = [row["name"] for row in read_rows(HAIR_RESEARCH / "missing-names.jsonl")]
    hair = [(row["names"], row["synonyms"]) for row in read_rows(HAIR_RESEARCH / "word-list.jsonl")] + names

    assert len(rows) > 1000 and hair and len(hair_ids & {row["id"] for row in rows}) > 400
    assert barred_pages(BARRED_SITES, rows, listed, hair) == set()


def test_no_new_clothing_word_rests_on_a_site_that_forbids_automated_reading():
    ids = {row["key"]: row["id"] for row in stored("selection")}
    tables = [read_rows(CLOTHING_RESEARCH / f"{name}.jsonl") for name in ("word-list", "missing-names")]
    new = {ids[row["key"]] for row in tables[0] if "key" in row}
    files = ("research", "checks", "source-quotes", "source-paraphrases", "synonym-evidence")
    rows = [row for name in files for row in stored(f"records/{name}") if row["id"] in new]

    assert len(new) > 500
    assert barred_pages(BARRED_SITES | BARRED_FOR_CLOTHING, tables, rows) == set()
    assert barred_pages(BARRED_FOR_CLOTHING, "https://www.bustle.com/style") == {"https://www.bustle.com/style"}


def test_sites_barred_later_are_cited_only_by_the_named_older_entries():
    keys = {row["id"]: row["key"] for row in stored("selection")}
    files = ("research", "checks", "source-quotes", "source-paraphrases", "synonym-evidence")
    rows = [*stored("design-words"), *(row for name in files for row in stored(f"records/{name}"))]
    citing = {row.get("key") or keys[row["id"]] for row in rows if barred_pages(BARRED_LATER, row)}

    assert citing == CITED_BEFORE_THE_LATER_SCAN
    data = "https://www.moedict.tw/a/%E9%AB%AE.json"
    assert barred_pages(BARRED_LATER, data, "https://www.moedict.tw/%E9%AB%AE", "https://notsohu.com/a") == {data}


LOLITA_CHECKED = {f"design:{name}_lolita" for name in ("punk", "hime", "qi", "military", "kuro", "shiro", "casual")}
LOLITA_NAMED = {f"design:{name}_lolita" for name in ("sailor", "country", "guro", "pirate", "deco")}


def test_variants_of_the_lolita_style_are_held_as_far_as_checked(built):
    ids, dataset = {row["key"]: row["id"] for row in stored("selection")}, cli.load(built[1])

    assert verified_words(built, LOLITA_CHECKED | LOLITA_NAMED).keys() == LOLITA_CHECKED
    for key in LOLITA_NAMED:
        assert set(dataset.records[ids[key]]["visual_traits"].values()) == {None}, key
    names = {key: dataset.entries[ids[key]]["names"] for key in LOLITA_CHECKED | LOLITA_NAMED}
    assert names["design:qi_lolita"]["ja"]["value"] == "華ロリ" and names["design:sailor_lolita"]["zh"]["value"] == "水手蘿莉塔"
    # The check found no second source for ロリータパンク, and none for a Chinese name of hime lolita.
    assert names["design:punk_lolita"]["ja"] is None and names["design:hime_lolita"]["zh"] is None


def test_older_lolita_words_have_their_checked_names(built):
    ids, entries = {row["key"]: row["id"] for row in stored("selection")}, cli.load(built[1]).entries
    expected = {
        "sweet_lolita": {"甘ロリ", "アマーロリ", "甜美蘿莉塔", "甜蘿莉"}, "wa_lolita": {"和風蘿莉"},
        "design:classic_lolita": {"古典蘿莉"}, "gothic_lolita": {"ゴスロリ", "歌德蘿莉塔", "哥德蘿莉塔"},
        "lolita_fashion": {"ロリータファッション", "ロリータ・ファッション"}, "ouji_fashion": {"王子ロリ", "王子蘿莉塔"},
    }
    held = {key: words(entries[ids[key]], "zh") | words(entries[ids[key]], "ja") for key in expected}

    assert {key: names - held[key] for key, names in expected.items() if names - held[key]} == {}
    assert entries[ids["sweet_lolita"]]["names"]["ja"]["value"] == "甘ロリ"


def test_no_kept_synonym_contains_a_refuted_one(built):
    entries = {entry["id"]: entry for entry in built[0].entries}
    evidence = stored("records/synonym-evidence")
    supported = {(row["id"], row["language"], row["value"]) for row in evidence if row["verdict"] == "supported"}
    refuted = [row for row in evidence if row["verdict"] == "refuted"]

    assert len(refuted) >= 5
    for row in refuted:
        entry_id, language = row["id"], row["language"]
        containing = {word for word in words(entries[entry_id], language) if normalise(row["value"]) in normalise(word)}
        assert {word for word in containing if (entry_id, language, word) not in supported} == set(), row["value"]


def stylebook_decisions(kind):
    """Return {key: decision} for the stylebook items of `kind`, after checking that none is missing."""
    decisions = {row["key"]: row for row in stored("records/stylebook-decisions")}
    keys = {row["key"] for row in stored("stylebook") if row["kind"] == kind}
    assert keys and keys - decisions.keys() == set()
    return {key: decisions[key] for key in keys}


def test_kept_styles_have_families(built):
    dataset = cli.load(built[1])
    ids = {row["id"] for row in stylebook_decisions("style").values() if "id" in row}
    styles = {entry_id for entry_id in ids if dataset.entries[entry_id]["category"]["value"] == "style"}

    assert len(styles) > 650
    assert [entry_id for entry_id in styles if not dataset.records[entry_id]["families"]] == []


def test_unknown_family_is_rejected(cache, tmp_path):
    inputs = copied_inputs(tmp_path)
    path = inputs / "records" / "stylebook-decisions.jsonl"
    rows = read_rows(path)
    [bauhaus] = [row for row in rows if row["key"] == "style:bauhaus"]
    bauhaus["families"] = ["sculpture"]
    write_rows(path, *rows)

    with pytest.raises(BuildError, match="sculpture"):
        build(inputs, read_claims(inputs, cache), tmp_path / "data")


def test_every_stylebook_style_is_decided(built):
    rows = stylebook_decisions("style").values()
    ids = [row["id"] for row in rows if "id" in row]

    assert len(ids) == len(set(ids)) == 809
    assert set(ids) <= cli.load(built[1]).entries.keys()


def test_one_meaning_is_one_style_entry(built):
    names = {}
    for entry in built[0].entries:
        if entry["category"]["value"] == "style" and entry["id"] > LAST_ID_BEFORE_RECORDS and entry["names"]["en"]:
            names.setdefault(normalise(entry["names"]["en"]["value"]), []).append(entry["id"])
    # Shown names only: two processes may share a synonym, as heat imaging and raised print do "thermography".
    assert {name: ids for name, ids in names.items() if len(ids) > 1} == {}

    guide = (INPUTS / "records" / "guide.md").read_text(encoding="utf-8")
    paired = {f"style:{key}": entry_id for entry_id, key in re.findall(r"\| (ek-\d{6}) \| `(\w+)` \|", guide)}
    decided = {key: row.get("id") for key, row in stylebook_decisions("style").items()}
    assert len(paired) > 90
    assert {key: (entry_id, decided[key]) for key, entry_id in paired.items() if decided[key] != entry_id} == {}


def test_omitted_style_has_a_reason():
    omitted = {key: row["omitted"] for key, row in stylebook_decisions("style").items() if "omitted" in row}

    assert len(omitted) == 5
    assert [key for key, reason in omitted.items() if not re.search("[\u4e00-\u9fff]", reason)] == []
    assert not omitted.keys() & selected_keys()


def test_every_creator_has_a_field(built):
    dataset, creators = cli.load(built[1]), stylebook_decisions("author")
    fields = {row["id"] for category in categories() if category["id"] == "creator" for row in category["subcategories"]}
    entries = [dataset.entries[row["id"]] for row in creators.values() if "id" in row]

    assert {key for key, row in creators.items() if "omitted" in row} == {DUPLICATE_CREATOR, *SEXUALISES_MINORS}
    assert {entry["domain"] for entry in entries} == {CREATOR_DOMAIN}
    everyone = [dataset.entries[entry_id]["subcategory"]["value"] for entry_id in dataset.domain_entries[CREATOR_DOMAIN]]
    assert set(everyone) == fields


def test_biography_text_is_removed():
    texts = {row["key"]: row["traits"] for row in stored("stylebook") if row["kind"] == "author"}

    assert {key for key, text in texts.items() if text is None} == SEXUALISES_MINORS
    assert [key for key, text in texts.items() for words in ABOUT_THE_PERSON if words in (text or "")] == []


def test_named_movements_are_styles():
    places = {row["key"]: row["subcategory"] for row in stored("decisions")}

    assert {places.get(key) for key in NAMED_MOVEMENTS} == {"style/movement"}


def test_science_fiction_left_the_movements():
    decisions = {row["key"]: row for row in stored("decisions")}

    assert {decisions[key]["subcategory"] for key in FORMER_MOVEMENTS} == {"style/concept"}
    assert not any("style/movement" in decisions[key]["secondary_categories"] for key in FORMER_MOVEMENTS)


NAMED_PEOPLE = {  # label in research/named-people.md that a search does not find -> a name of its creator
    "photographers of the magazine Provoke": "Provoke", "Pili series": "Pili", "Fuji (Instax)": "FUJIFILM",
    "LOMO / Lomography": "LOMO",
    "Alois Senefelder": "Aloys Senefelder",  # no page with this spelling is among the sources
}
PASSED_OVER = {"Netflix", "Facebook", "IBM", "KOCCA", "Clip Studio", "Chinese Communist Party"}  # the list in the spec
MAKERS_NOW_NAMED = {  # the texts of the last round described them without a name
    "Kazuo Miyagawa", "Arnaldo Ginna", "Bruno Corra", "Max Fleischer", "Te Wei", "Wan Guchan", "Will Vinton",
    "Gisèle Ansorge", "Nag Ansorge", "Ernst Keller", "Armin Hofmann", "Wes Wilson", "Victor Moscoso",
}
DESIGNERS = ("architect", "interior-designer", "product-designer", "fashion-designer")


def creators_of(dataset):
    return {entry_id: dataset.records.get(entry_id) for entry_id in dataset.domain_entries[CREATOR_DOMAIN]}


def without_a_role(dataset):
    return {entry_id for entry_id, record in creators_of(dataset).items() if not (record and record["role"])}


def test_every_creator_has_a_role(built):
    dataset = cli.load(built[1])

    assert len(creators_of(dataset)) > 1217 + 150
    assert without_a_role(dataset) == set()


def creator_words(built):
    dataset = cli.load(built[1])
    entries = [dataset.entries[entry_id] for entry_id in creators_of(dataset)]
    return {normalise(word) for entry in entries for language in ("zh", "ja", "en") for word in words(entry, language)}


def test_everyone_named_in_the_last_round_is_a_creator(built, capsys):
    table = (DESIGN_RESEARCH / "named-people.md").read_text(encoding="utf-8")
    named = {NAMED_PEOPLE.get(name, name) for name in re.findall(r"^\| ek-\d{6} \| ([^|]+) \|", table, re.MULTILINE)}
    held = creator_words(built)
    not_held = {name for name in named | MAKERS_NOW_NAMED if normalise(name) not in held}

    assert len(named) > 55 and PASSED_OVER < named
    not_found = {name for name in not_held if main(["search", name, "--domain", CREATOR_DOMAIN], root=built[1])}
    assert not_found == PASSED_OVER


def test_people_mentioned_in_passing_are_no_creators(built):
    held = creator_words(built)

    assert {name for name in PASSED_OVER | {"André Courrèges", "Sen no Rikyu"} if normalise(name) in held} == set()


def test_every_invention_has_a_visible_effect(built, capsys):
    dataset = cli.load(built[1])
    inventors = {
        entry_id: record for entry_id, record in creators_of(dataset).items()
        if "inventor" in [role["value"] for role in record["role"]]
    }

    assert len(inventors) >= 15
    for entry_id, record in inventors.items():
        effects = [any(dataset.records[link["value"]]["visual_traits"].values()) for link in record["created"]]
        assert effects and all(effects), entry_id
        assert main(["show", entry_id], root=built[1]) == 0
        assert "\n創造的技術：" in capsys.readouterr().out, entry_id  # else each of them is shown as a designed work


def test_inventor_without_an_invention_is_named(cache, tmp_path):
    inputs = copied_inputs(tmp_path)
    [inventor] = [row["id"] for row in stored("selection") if row["key"] == "author:harry_brearley"]
    path = inputs / "records" / "research.jsonl"
    write_rows(path, *[row for row in read_rows(path) if (row["id"], row["field"]) != (inventor, "created")])

    with pytest.raises(BuildError, match=f"{inventor} is an inventor"):
        build(inputs, read_claims(inputs, cache), tmp_path / "data")


def verified_by_role(built, capsys):
    """Return {role: English names of the verified creators that a search for the role lists}."""
    found = {}
    for role in DESIGNERS:
        assert main(["search", role, "--domain", CREATOR_DOMAIN, "--all", "--json"], root=built[1]) == 0
        results = json.loads(capsys.readouterr().out)["results"]
        found[role] = {result["names"]["en"] for result in results if result["verified_by"]}
    return found


def test_ten_verified_creators_for_each_design_role(built, capsys):
    found = verified_by_role(built, capsys)

    assert {role: len(names) for role, names in found.items() if len(names) < 10} == {}
    assert "Zaha Hadid" in found["architect"] and "Eileen Gray" in found["interior-designer"]
    assert "Hans J. Wegner" in found["product-designer"] and "Issey Miyake" in found["fashion-designer"]


def test_designer_whose_role_has_one_page_is_not_counted(built, capsys):
    found = verified_by_role(built, capsys)

    assert normalise("Gerrit Rietveld") in creator_words(built)
    assert "Gerrit Rietveld" not in found["architect"] | found["product-designer"]
    assert "Lilly Reich" not in found["interior-designer"]


def lines_shown(built, capsys, key, *starts):
    [entry_id] = [row["id"] for row in stored("selection") if row["key"] == key]
    assert main(["show", entry_id], root=built[1]) == 0
    return [line for line in capsys.readouterr().out.splitlines() if line.startswith(starts)]


def test_piece_and_its_designers_show_each_other(built, capsys):
    [designer] = lines_shown(built, capsys, "design:wassily_chair", "設計者：")
    assert designer.startswith("設計者：馬塞爾·布勞耶")
    assert any("瓦西里B3椅" in line for line in lines_shown(built, capsys, "author:marcel_breuer", "設計的作品："))
    assert len(lines_shown(built, capsys, "design:lc4_chaise_longue", "設計者：")) == 3  # all who shared the design


def test_style_by_inventors_is_their_invention(built, capsys):
    makers = lines_shown(built, capsys, "ink_wash_animation", "設計者：", "發明者：")
    assert len(makers) == 4 and all(line.startswith("發明者：") for line in makers)
    [created] = lines_shown(built, capsys, "author:qian_jiajun", "創造的技術：", "設計的作品：")
    assert created.startswith("創造的技術：水墨動畫")
    assert lines_shown(built, capsys, "design:weathering_steel", "設計者：", "發明者：")[0].startswith("發明者：美國鋼鐵公司")
    [inventor] = lines_shown(built, capsys, "graphite_(medium)", "設計者：", "發明者：")
    assert inventor.startswith("發明者：") and "ek-010908" in inventor and "Joseph Hardtmuth" in inventor
    [created] = lines_shown(built, capsys, "author:nicolas_jacques_conte", "創造的技術：", "設計的作品：")
    assert created.startswith("創造的技術：") and "ek-001876" in created and "Joseph Hardtmuth" in created
    [role] = lines_shown(built, capsys, "author:michael_thonet", "角色：發明者")
    assert "已查證" in role
    # An inventor's named piece stays a design.
    assert lines_shown(built, capsys, "design:chair_no_14", "設計者：", "發明者：")[0].startswith("設計者：")


def test_disputed_credit_is_noted_where_the_reader_meets_it(built, capsys):
    for key in ("design:brno_chair", "design:barcelona_chair", "design:marshmallow_sofa", "design:stainless_steel"):
        credited = lines_shown(built, capsys, key, "設計者：", "發明者：")
        assert credited and all("歸屬說明：" in line and "爭議" in line for line in credited), key
    [carbon] = lines_shown(built, capsys, "design:carbon_fiber", "設計者：", "發明者：")
    assert "進藤昭男" in carbon and "聚丙烯腈" in carbon  # he made one kind of it

    noted = {(row["id"], row["value"]) for row in stored("records/research") if row.get("credit_note")}
    outcomes = read_rows(DESIGN_RESEARCH / "creator-outcomes.jsonl")
    disputed = {(row["id"], row["link"]) for row in outcomes if row["outcome"] == "disputed credit"}
    assert disputed and disputed <= noted


REGIONAL_FORMS = {  # generic word -> its regional forms, each link found on pages and checked
    # Gassho-zukuri is none: its pages describe a house with a thatched roof, not a kind of thatched roof.
    "design:thatched_roof": {"regional:english_thatched_roof"},
    "design:stilt_house": {"regional:diaojiaolou", "regional:malay_stilt_house"},
    "canopy_bed": {
        "design:canopy_bed_jiazichuang", "design:alcove_bed", "design:taiwanese_red_canopy_bed",
        "design:peranakan_wedding_bed",
    },
    "design:rocking_chair": {"design:boston_rocker"},
    "regional:screen_furniture": {
        "design:folding_screen", "design:tsuitate", "design:chinese_folding_screen", "design:coromandel_screen",
        "design:sun_moon_and_five_peaks_screen", "design:single_panel_screen_on_stand",
    },
    "regional:mirror_stand": {"design:kyodai", "design:gyeongdae", "design:five_panel_mirror_stand"},
    "regional:medicine_chest": {"design:japanese_medicine_chest", "design:yakjang"},
}


def words_added_for_regions():
    return {key for key in selected_keys() if key.startswith("regional:")}


def regional_outcomes(outcome):
    rows = [row for row in read_rows(DESIGN_RESEARCH / "regional-outcomes.jsonl") if row["outcome"] == outcome]
    assert [row for row in rows if not row["reason"].strip()] == []
    return rows


def test_every_checked_link_joins_a_form_to_its_generic_word(built):
    keys = {row["id"]: row["key"] for row in stored("selection")}
    links = [
        (keys[record["id"]], keys[link["value"]], link["verified_by"])
        for record in cli.load(built[1]).records.values() for link in record.get("regional_form_of", [])
    ]

    assert len(links) == 19
    assert sorted(links) == sorted((form, generic, "ai") for generic, forms in REGIONAL_FORMS.items() for form in forms)
    left_out = {(row["form"], row["generic"]) for row in regional_outcomes("link left out")}
    assert ("design:gassho_zukuri", "design:thatched_roof") in left_out
    assert not left_out & {link[:2] for link in links}


def test_generic_word_shows_shared_look_differences_and_forms(built, capsys):
    [form] = lines_shown(built, capsys, "design:thatched_roof", "地區版本：")
    assert "English thatched roof" in form and "已查證" in form
    [generic] = lines_shown(built, capsys, "regional:english_thatched_roof", "通用詞：")
    assert "茅草屋頂" in generic and "已查證" in generic
    [rocker] = lines_shown(built, capsys, "design:rocking_chair", "地區版本：")
    assert "ek-009717" in rocker and "ek-010475" in lines_shown(built, capsys, "design:boston_rocker", "通用詞：")[0]
    beds = lines_shown(built, capsys, "canopy_bed", "地區版本：")
    assert {bed.split("（")[0]: "未查證" in bed for bed in beds} == {
        "地區版本：拔步床": False, "地區版本：架子床": True, "地區版本：紅眠床": False,
        "地區版本：Peranakan wedding bed": True,  # each with its own mark
    }

    [stand] = [row["id"] for row in stored("selection") if row["key"] == "regional:mirror_stand"]
    assert main(["show", stand], root=built[1]) == 0
    shown = capsys.readouterr().out
    for part in ("梳妝時把鏡子立起來的座架", "日本有在帶抽屜的箱上加掛鏡架", "韓國多是掀起上蓋", "中國有背後做成屏風狀"):
        assert part in shown


def test_thatched_roof_shows_how_regions_differ(built, capsys):
    [roof] = [row["id"] for row in stored("selection") if row["key"] == "design:thatched_roof"]
    assert main(["show", roof], root=built[1]) == 0
    [look] = [line for line in capsys.readouterr().out.splitlines() if line.startswith("中文視覺特徵：")]

    assert "已查證" in look
    for part in ("通常坡度陡", "英格蘭過去最常見的長麥稈屋頂", "東安格利亞傳統上也用蘆葦", "以芒草為主要材料", "連牆面也是植物材料"):
        assert part in look
    assert len(regional_outcomes("difference shown")) == 4 and len(regional_outcomes("difference left out")) == 2


def test_generic_word_without_a_shared_look_is_listed(built):
    without = REGIONAL_FORMS.keys() - verified_words(built, REGIONAL_FORMS).keys()

    assert without == {row["generic"] for row in regional_outcomes("no shared look")}


def test_at_most_20_words_are_added_for_regions():
    assert len(words_added_for_regions()) <= 20  # generic words included


def test_words_added_for_regions_stay_out_of_the_other_counts():
    added = words_added_for_regions()

    assert {"regional:screen_furniture", "regional:mirror_stand", "regional:medicine_chest"} < added
    # The count of design words takes the keys "design:", that of verified words the two reviewed lists.
    assert added <= {row["key"] for row in stored("design-words") if not row["key"].startswith("design:")}
    assert not added & (priority_words("furniture/list.jsonl") | priority_words("word-list.jsonl"))
