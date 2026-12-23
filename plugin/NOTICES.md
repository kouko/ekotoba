# Notices

The data in `data/` comes from the sources below. Each heading is the source id
in `data/sources.json`, and every value in the dataset names its source by that
id. The licence texts are copied from the sources at the versions named here.

## amenorira

- Name: danbooru-tags-data-zh
- URL: https://github.com/amenorira/danbooru-tags-data-zh
- Version: 1dbec95e6610eab4ea2afa84a422abca15d0995b
- Licence: MIT

Used for Chinese descriptions, in `data/descriptions/amenorira.jsonl`, and for Chinese names and synonyms.
Changed: converted from Simplified to Traditional Chinese.

This version was published under the MIT licence below. Later versions, since
2026-12-20, have another licence, MITNC-1.0 with a NO CLAUDE clause. Nothing
from them is used here.

```text
MIT License

Copyright (c) 2026 amenorira

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## boorutan

- Name: booru-japanese-tag
- URL: https://github.com/boorutan/booru-japanese-tag
- Version: cec5f7eefbe5c3addd8fb9338d11435518ae8ccf
- Licence: MIT

Used for Japanese names and synonyms, from the list `danbooru-jp.csv`.

```text
MIT License

Copyright (c) 2024 boorutan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## danbooru-wiki

- Name: Danbooru wiki, from danbooru-db
- URL: https://huggingface.co/datasets/JackBinary/danbooru-db
- Version: ac9f38e8007965af819e627733d5ce9634040c25
- Licence: no reuse licence stated; local use only

Not shipped. No text of the Danbooru wiki is in this plugin or in the Git
repository. The build tools can store English descriptions in a file that stays
on the machine of the user, and the lookup marks them as local.

## ekotoba

- Name: ekotoba
- Version: 1

The project's own content: categories, corrections and some names, marked as made
by AI or by hand. No licence is stated for it.

## tagcomplete

- Name: a1111-sd-webui-tagcomplete
- URL: https://github.com/DominikDoom/a1111-sd-webui-tagcomplete
- Version: 2706e306f65fb1d3f4a150e6eb57b874ab8ee240
- Licence: MIT

Used for the anime tags, usage counts, English names and tag aliases.

```text
MIT License

Copyright (c) 2022 Dominik Reh

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## tagdb-updater

- Name: tagdb-updater
- URL: https://github.com/PYU224/tagdb-updater
- Version: 299155ff8778a4d7ec11c664545997137c824507
- Licence: MIT

Used for Japanese names and synonyms. It fills gaps from community lists, among
them `boorutan`, whose notice is above.

```text
MIT License

Copyright (c) 2026 PYU224

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## wangjue520

- Name: danbooru-zh-dict
- URL: https://github.com/wangjue520/danbooru-zh-dict
- Version: 7054ae0949d88e5c39fe0754ad0d5798c783a4c4
- Licence: MIT

Used for Chinese names and synonyms. Changed: converted from Simplified to
Traditional Chinese.

This data derives from `amenorira`, taken while that was under the MIT licence.
Both notices are kept: the text below holds that of wangjue520 and, under
"Third-party data", that of amenorira.

```text
MIT License

Copyright (c) 2026 wangjue520

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

--------------------------------------------------------------------------------
Third-party data

dist/ incorporates translations derived from danbooru-tags-data-zh
(https://github.com/amenorira/danbooru-tags-data-zh), used under the MIT License:

  MIT License

  Copyright (c) 2026 amenorira

  Permission is hereby granted, free of charge, to any person obtaining a copy
  of this software and associated documentation files (the "Software"), to deal
  in the Software without restriction, including without limitation the rights
  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
  copies of the Software, and to permit persons to whom the Software is
  furnished to do so, subject to the following conditions:

  The above copyright notice and this permission notice shall be included in
  all copies or substantial portions of the Software.

  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
  SOFTWARE.

Tag lists and aliases are also derived from Danbooru via licyk/danbooru_tags,
DominikDoom/a1111-sd-webui-tagcomplete, newtextdoc1111/danbooru-tag-csv and the
NSFW-API Danbooru wiki dump.
```

## wikidata

- Name: Wikidata
- URL: https://www.wikidata.org/
- Version: revision per item, shown with each value
- Licence: CC0-1.0

Used for names and synonyms of style and texture terms. The structured data of
Wikidata is dedicated to the public domain under CC0 1.0:
https://creativecommons.org/publicdomain/zero/1.0/

## wikipedia

- Name: Wikipedia
- URL: https://www.wikipedia.org/
- Version: revision per article, shown with each value
- Licence: CC BY-SA 4.0

Used for descriptions, all in `data/descriptions/wikipedia.jsonl`. The texts are
by the contributors of the Wikipedia articles. Each one is stored and shown with
its article URL and revision number, which lead to the article and its authors.

Licence: Creative Commons Attribution-ShareAlike 4.0 International,
https://creativecommons.org/licenses/by-sa/4.0/

Changed: the texts were shortened to the introduction of the article, and
Chinese texts were converted to Traditional Chinese. The adapted texts in that file remain
under CC BY-SA 4.0.
