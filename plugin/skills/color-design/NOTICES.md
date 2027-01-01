# Notices

The data in `data/` comes from the sources below. Each heading is the source id
in `data/sources.json`, and every value in the dataset names its source by that
id. The licence texts are copied from the sources at the versions named here,
unless an entry says otherwise.

`pipeline/palettes.py` fetches and reshapes these sources. What it stores per
palette or colour is the source's own colour values, names and tags; the
`computed_metrics` and `estimated_feel` objects in `data/palettes.jsonl` are
this project's own calculations over those values.

## chromotome

- Name: chromotome
- URL: https://github.com/kgolid/chromotome
- Version: master branch, retrieved 2026-12-30
- Licence: MIT

Used for palettes in `data/palettes.jsonl`, including each palette's name and
the pack name in `source_tags`.

```text
MIT License

Copyright (c) 2019 Kjetil Midtgarden Golid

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

## nice-color-palettes

- Name: nice-color-palettes
- URL: https://github.com/Experience-Monks/nice-color-palettes
- Version: master branch, `1000.json`, retrieved 2026-12-30
- Licence: MIT

Used for palettes in `data/palettes.jsonl`.

```text
The MIT License (MIT)
Copyright (c) 2016 Jam3

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE
OR OTHER DEALINGS IN THE SOFTWARE.
```

## nippon-colors

- Name: NIPPON COLORS (nippon-colors)
- URL: https://github.com/xiaohk/nippon-colors
- Version: master branch, retrieved 2026-12-30
- Licence: MIT

Used for the Japanese colour names, readings and hex values in
`data/colors.jsonl`.

```text
MIT License

Copyright (c) 2017 Jay Wong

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

## primitives

- Name: Primitives — 100 Human Emotions in Color
- URL: https://github.com/secondrealm/primitives
- Version: main branch, retrieved 2026-12-30
- Licence: MIT

Used for palettes in `data/palettes.jsonl`, including each palette's emotion
name and the tags in `source_tags`.

```text
MIT License

Copyright (c) 2026 Eric Rhodes (Second Realm)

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

## sanzo-wada

- Name: A Dictionary of Color Combinations (Sanzo Wada, as digitized by
  mattdesl)
- URL: https://github.com/mattdesl/dictionary-of-colour-combinations
- Version: master branch, `colors.json`, retrieved 2026-12-30
- Licence: MIT

Used for palettes in `data/palettes.jsonl`, including each combination's
swatch names.

```text
The MIT License (MIT)
Copyright (c) 2020 Matt DesLauriers

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE
OR OTHER DEALINGS IN THE SOFTWARE.
```

## traditional-chinese-colors

- Name: Traditional Chinese Colors
- URL: https://github.com/SelinLee/traditional-chinese-colors
- Version: `open-source` branch, retrieved 2026-12-30
- Licence: MIT (code) / CC BY 4.0 (data)

Used for the Chinese colour names, readings, English renderings and hex values
in `data/colors.jsonl`. That file is data from the upstream `data/` folder, so
the CC BY 4.0 data licence applies to the values taken from it; the MIT text
below covers the upstream code, which this project does not copy.

The data is licensed CC BY 4.0 by Selin-Lee:
https://creativecommons.org/licenses/by/4.0/
Changed: values were normalized to uppercase hex and given this project's ids
and computed luma. These records in `data/colors.jsonl` are an adapted subset
of the upstream dataset.

```text
MIT License

Copyright (c) 2026 Selin-Lee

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

Traditional colour data from *Traditional Chinese Colors*
(https://github.com/SelinLee/traditional-chinese-colors) by Selin-Lee,
licensed CC BY 4.0.
