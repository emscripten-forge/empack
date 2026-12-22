# Changelog

<!-- <START NEW CHANGELOG ENTRY> -->

## 6.1.1

### What's Changed
* Pack the requested package when micromamba installs extras by @DerThorsten in https://github.com/emscripten-forge/empack/pull/133

**Full Changelog**: https://github.com/emscripten-forge/empack/compare/v6.1.0...v6.1.1

<!-- <END NEW CHANGELOG ENTRY> -->

## 6.1.0

### What's Changed
* Keep setuptools in packed environments by @anutosh491 in https://github.com/emscripten-forge/empack/pull/130
* Support symlinks by @IsabelParedes in https://github.com/emscripten-forge/empack/pull/132

**Full Changelog**: https://github.com/emscripten-forge/empack/compare/v6.0.1...v6.1.0

## 6.0.1

### What's Changed
* Fix typos by @davidbrochart in https://github.com/emscripten-forge/empack/pull/128
* allow pyi files by @DerThorsten in https://github.com/emscripten-forge/empack/pull/129

### New Contributors
* @davidbrochart made their first contribution in https://github.com/emscripten-forge/empack/pull/128

**Full Changelog**: https://github.com/emscripten-forge/empack/compare/v6.0.0...v6.0.1

## 6.0.0

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.1.2...3d96b77cfcb39db09ab39e6b622840dc55adcd3b))

### Enhancements made

- Fix: Do not treat mount points as packages in the empack lock [#126](https://github.com/emscripten-forge/empack/pull/126) ([@martinRenou](https://github.com/martinRenou))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-06-16&to=2025-06-30&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2025-06-16..2025-06-30&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2025-06-16..2025-06-30&type=Issues)

## 5.1.2

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.1.1...95bd944e873700226f9afd259a1854875dc7e8ae))

### Enhancements made

- Add "depends" to empack_env_meta.json [#125](https://github.com/emscripten-forge/empack/pull/125) ([@AnastasiaSliusar](https://github.com/AnastasiaSliusar))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-05-13&to=2025-06-16&type=c))

[@AnastasiaSliusar](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AAnastasiaSliusar+updated%3A2025-05-13..2025-06-16&type=Issues)

## 5.1.1

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.1.0...afbb527b6c0c5cdff234ab7d9a94e5fe35365369))

### Bugs fixed

- Fix missing channel entry for Pip pkg [#122](https://github.com/emscripten-forge/empack/pull/122) ([@martinRenou](https://github.com/martinRenou))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-05-13&to=2025-05-13&type=c))

[@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2025-05-13..2025-05-13&type=Issues)

## 5.1.0

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.9...41726aaf1ad9c1f9d471e3eb50954ca2e4d7ead8))

### Enhancements made

- Add a channel to each package on empack_env_meta.json [#120](https://github.com/emscripten-forge/empack/pull/120) ([@AnastasiaSliusar](https://github.com/AnastasiaSliusar))

### Bugs fixed

- Pin click, excluding breaking changes [#121](https://github.com/emscripten-forge/empack/pull/121) ([@martinRenou](https://github.com/martinRenou))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-04-02&to=2025-05-13&type=c))

[@AnastasiaSliusar](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AAnastasiaSliusar+updated%3A2025-04-02..2025-05-13&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2025-04-02..2025-05-13&type=Issues)

## 5.0.9

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.8...66b7db9a9d4db52286b05d116d1e4c751fed1845))

### Bugs fixed

- convert to str [#118](https://github.com/emscripten-forge/empack/pull/118) ([@DerThorsten](https://github.com/DerThorsten))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-04-02&to=2025-04-02&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2025-04-02..2025-04-02&type=Issues)

## 5.0.8

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.7...5862c9816e6fd55885ff6b7e81972e906df25638))

### Bugs fixed

- include dist info files for pip [#117](https://github.com/emscripten-forge/empack/pull/117) ([@DerThorsten](https://github.com/DerThorsten))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-03-31&to=2025-04-02&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2025-03-31..2025-04-02&type=Issues)

## 5.0.7

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.6...7bc0706151abea9aac86216488d7f482c7c958e5))

### Bugs fixed

- Fix default handling [#116](https://github.com/emscripten-forge/empack/pull/116) ([@DerThorsten](https://github.com/DerThorsten))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-03-18&to=2025-03-31&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2025-03-18..2025-03-31&type=Issues)

## 5.0.6

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.5...412d475a55c851501a09d3143f1319cfbf7d56d5))

### Bugs fixed

- do not remove tests from numpy [#115](https://github.com/emscripten-forge/empack/pull/115) ([@DerThorsten](https://github.com/DerThorsten))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-01-28&to=2025-03-18&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2025-01-28..2025-03-18&type=Issues)

## 5.0.5

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.4...2bb1b237d7f9b186716a1d984a262b9a36e5ca56))

### Bugs fixed

- Fix `TypeError` noticed in conda-forge release [#114](https://github.com/emscripten-forge/empack/pull/114) ([@agriyakhetarpal](https://github.com/agriyakhetarpal))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-01-27&to=2025-01-28&type=c))

[@agriyakhetarpal](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Aagriyakhetarpal+updated%3A2025-01-27..2025-01-28&type=Issues)

## 5.0.4

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.3...e447e2334ed0f721277923cda623bb755abfc210))

### Bugs fixed

- Replace deprecated `appdirs` with `platformdirs`, fix config path lookup with non `conda`-based environments [#113](https://github.com/emscripten-forge/empack/pull/113) ([@agriyakhetarpal](https://github.com/agriyakhetarpal))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-01-24&to=2025-01-27&type=c))

[@agriyakhetarpal](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Aagriyakhetarpal+updated%3A2025-01-24..2025-01-27&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2025-01-24..2025-01-27&type=Issues)

## 5.0.3

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.2...62778c0e1ef3bb56789d5caf65aa93deb4a654dd))

### Bugs fixed

- Undo removal of archives for allowing kernels to link at runtime [#112](https://github.com/emscripten-forge/empack/pull/112) ([@anutosh491](https://github.com/anutosh491))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2025-01-17&to=2025-01-24&type=c))

[@anutosh491](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Aanutosh491+updated%3A2025-01-17..2025-01-24&type=Issues)

## 5.0.2

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.1...dc0a88ea7ba1e561b00fbe08757319f08cd96211))

### Enhancements made

- Undo removal of include dirs for allowing kernels to access headers [#111](https://github.com/emscripten-forge/empack/pull/111) ([@anutosh491](https://github.com/anutosh491))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-10-23&to=2025-01-17&type=c))

[@anutosh491](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Aanutosh491+updated%3A2024-10-23..2025-01-17&type=Issues)

## 5.0.1

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v5.0.0...2e15e5060a9aba274f81c12d504c4c80245e898e))

### Bugs fixed

- Support missing url field [#110](https://github.com/emscripten-forge/empack/pull/110) ([@trungleduc](https://github.com/trungleduc))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-10-21&to=2024-10-23&type=c))

[@trungleduc](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Atrungleduc+updated%3A2024-10-21..2024-10-23&type=Issues)

## 5.0.0

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v4.0.3...3046105d179d5db47d83fdd00fcdc2f72bfd0a53))

### Enhancements made

- Pass package source URL to URL factory [#109](https://github.com/emscripten-forge/empack/pull/109) ([@trungleduc](https://github.com/trungleduc))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-10-15&to=2024-10-21&type=c))

[@trungleduc](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Atrungleduc+updated%3A2024-10-15..2024-10-21&type=Issues)

## 4.0.3

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v4.0.2...cd6efc3636047c4e639bbebd4ce823730097672c))

### Enhancements made

- Add package url factory [#108](https://github.com/emscripten-forge/empack/pull/108) ([@trungleduc](https://github.com/trungleduc))

### Bugs fixed

- restrict package versions in integration test [#107](https://github.com/emscripten-forge/empack/pull/107) ([@DerThorsten](https://github.com/DerThorsten))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-09-05&to=2024-10-15&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2024-09-05..2024-10-15&type=Issues) | [@trungleduc](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Atrungleduc+updated%3A2024-09-05..2024-10-15&type=Issues)

## 4.0.2

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v4.0.1...897c502bea3fcb0eb837784a1dd679a1622cef6a))

### Merged PRs

- Revert "Change list-of-POSIX-paths to list-of-strings in yield of `iterate_pip_pkg_record()` function" [#106](https://github.com/emscripten-forge/empack/pull/106) ([@martinRenou](https://github.com/martinRenou))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-09-02&to=2024-09-05&type=c))

[@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2024-09-02..2024-09-05&type=Issues)

## 4.0.1

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v4.0.0...e2e881969207b2454f616e182ce68b4936f1d48b))

### Bugs fixed

- Change list-of-POSIX-paths to list-of-strings in yield of `iterate_pip_pkg_record()` function [#104](https://github.com/emscripten-forge/empack/pull/104) ([@michaelweinold](https://github.com/michaelweinold))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-06-17&to=2024-09-02&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2024-06-17..2024-09-02&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2024-06-17..2024-09-02&type=Issues) | [@michaelweinold](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Amichaelweinold+updated%3A2024-06-17..2024-09-02&type=Issues)

## 4.0.0

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v3.3.4...d3360ca7a178ab442fc68c2e59d894b34923bb55))

The main highlight of this release is the new filtering logic. We used to filter out many files from the packed environment due to using very restrictive include rules. We now include **everything by default** fixing many reporting issues concerning package data. We only filter out files if there are explicit rules for filtering them.

### Enhancements made

- Filtering: Include everything by default [#98](https://github.com/emscripten-forge/empack/pull/98) ([@martinRenou](https://github.com/martinRenou))

### Maintenance and upkeep improvements

- Fix backward compat on config files [#102](https://github.com/emscripten-forge/empack/pull/102) ([@martinRenou](https://github.com/martinRenou))
- Update CI to using latest emscripten-forge platform and Python version [#99](https://github.com/emscripten-forge/empack/pull/99) ([@martinRenou](https://github.com/martinRenou))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-05-21&to=2024-06-17&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2024-05-21..2024-06-17&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2024-05-21..2024-06-17&type=Issues)

## 3.3.4

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v3.3.3...784118763a5fd903569df7b1ef686a9c54eaa1e4))

### Enhancements made

- Add Include/Exclude Patterns for `pint` Package to `empack_config` (#2) [#97](https://github.com/emscripten-forge/empack/pull/97) ([@michaelweinold](https://github.com/michaelweinold))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-04-26&to=2024-05-21&type=c))

[@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2024-04-26..2024-05-21&type=Issues) | [@michaelweinold](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Amichaelweinold+updated%3A2024-04-26..2024-05-21&type=Issues)

## 3.3.3

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v3.3.2...d6ae4fc42fe79aa7a60f4b70fa72245e1e7566a3))

### Enhancements made

- use abspath when comparing dirs [#95](https://github.com/emscripten-forge/empack/pull/95) ([@DerThorsten](https://github.com/DerThorsten))

### Bugs fixed

- Fix rules for pyvis [#96](https://github.com/emscripten-forge/empack/pull/96) ([@martinRenou](https://github.com/martinRenou))
- use abspath when comparing dirs [#95](https://github.com/emscripten-forge/empack/pull/95) ([@DerThorsten](https://github.com/DerThorsten))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-02-05&to=2024-04-26&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2024-02-05..2024-04-26&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2024-02-05..2024-04-26&type=Issues)

## 3.3.2

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v3.3.1...d742539ef5f7fdf4afb94561d4026a7976ebc629))

### Enhancements made

- Update config for urllib and certifi [#94](https://github.com/emscripten-forge/empack/pull/94) ([@martinRenou](https://github.com/martinRenou))

### Other merged PRs

- Update CI script [#93](https://github.com/emscripten-forge/empack/pull/93) ([@trungleduc](https://github.com/trungleduc))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-01-29&to=2024-02-05&type=c))

[@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2024-01-29..2024-02-05&type=Issues) | [@trungleduc](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Atrungleduc+updated%3A2024-01-29..2024-02-05&type=Issues)

## 3.3.1

([Full Changelog](https://github.com/emscripten-forge/empack/compare/v3.3.0...d8d48c6779696aac0a695fe162fd7c38f698073e))

### Enhancements made

- fixes for voici windows build [#90](https://github.com/emscripten-forge/empack/pull/90) ([@pjaggi1](https://github.com/pjaggi1))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2024-01-03&to=2024-01-29&type=c))

[@pjaggi1](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3Apjaggi1+updated%3A2024-01-03..2024-01-29&type=Issues)

## 3.3.0

([Full Changelog](https://github.com/emscripten-forge/empack/compare/3.2.0...05620f8cb46b1455e1ac97050425356fe4346bac))

### Enhancements made

- Allow packing extra files into the output environment [#87](https://github.com/emscripten-forge/empack/pull/87) ([@DerThorsten](https://github.com/DerThorsten))

### Maintenance and upkeep improvements

- Releaser: Remove non needed step [#89](https://github.com/emscripten-forge/empack/pull/89) ([@martinRenou](https://github.com/martinRenou))
- Setup releaser [#88](https://github.com/emscripten-forge/empack/pull/88) ([@martinRenou](https://github.com/martinRenou))

### Contributors to this release

([GitHub contributors page for this release](https://github.com/emscripten-forge/empack/graphs/contributors?from=2023-11-16&to=2024-01-03&type=c))

[@DerThorsten](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3ADerThorsten+updated%3A2023-11-16..2024-01-03&type=Issues) | [@martinRenou](https://github.com/search?q=repo%3Aemscripten-forge%2Fempack+involves%3AmartinRenou+updated%3A2023-11-16..2024-01-03&type=Issues)
