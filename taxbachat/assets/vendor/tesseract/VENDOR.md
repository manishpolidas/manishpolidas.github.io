# Vendored OCR engine: Tesseract.js

Loaded only when someone clicks "Read a photo or scanned PDF" on the salary slip decoder. It runs in a web worker on
the visitor's device. Nothing is fetched from a CDN: the page sets `workerPath`, `corePath` and `langPath` to these files.

Fetched on 2026-12-10 with `npm pack`. Each tarball's SHA-512 matched the registry's `dist.integrity`, and each file below
was copied unchanged and its SHA-256 matched the same file read out of the tarball.

| Package | Version | Licence | Tarball SHA-256 |
|---|---|---|---|
| tesseract.js | 6.0.1 (latest 6.x; 7.0.0 is newer) | Apache-2.0 | 4a208f2560a527ea9fc339ba2fdf125c13bca6638c194a149379601a1418d0ed |
| tesseract.js-core | 6.1.2 | Apache-2.0 | 1b5863e7d912de9fc639222a38ede7876b2344565f8ad8d9527b242b0d793e24 |
| @tesseract.js-data/eng | 1.0.0 | package.json says MIT; the data is Tesseract's `tessdata_best` (Apache-2.0) | c9bddf2e2f0a214ac7918f3f4a3caf45e09ce8674fe26662ae7787ac8927f7bb |

| File here | From | Bytes | SHA-256 |
|---|---|---|---|
| `tesseract.min.js` | tesseract.js `dist/tesseract.min.js` | 62,961 | 10fff78484067759c43028a02a72d76d0b90eb17302bb23b58a9ec5410bc928b |
| `worker.min.js` | tesseract.js `dist/worker.min.js` | 111,162 | 38645599043239c0eb6db08a6504a92dcdc292200535f3e9339cd77c4443b842 |
| `core/tesseract-core-simd-lstm.wasm.js` | tesseract.js-core (WebAssembly with SIMD, LSTM engine only, wasm embedded) | 3,954,569 | 9d7c43fb206dc9f48475228b46bf35f888fa9e6259da2e67d5a75c77049f2dc7 |
| `lang/eng.traineddata.gz` | @tesseract.js-data/eng `4.0.0_best_int/eng.traineddata.gz` (English, LSTM only, integer model) | 2,952,873 | 45b4cb346724ac1774f1c36f42f182b887bcdb28ebe63e6fff90ac41f3fcff91 |
| `LICENSE-tesseract.js.txt`, `LICENSE-tesseract.js-core.txt` | Apache License 2.0 text from each package | 11,357 and 11,358 | |
| `tesseract.min.js.LICENSE.txt`, `worker.min.js.LICENSE.txt` | notices for code bundled in the two scripts | | |

Total about 7.1 MB, all loaded on demand and never on page load.

Not included: the non-SIMD core (`tesseract-core-lstm.wasm.js`, another 3.9 MB) and the legacy engine. Browsers without
WebAssembly SIMD (before Chrome 91, Firefox 89, Safari 16.4) cannot run the reader; the page says so and offers
paste and PDF text instead.
