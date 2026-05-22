# Source Files

Place upstream source fonts in this directory before building.

Expected layout:

```text
sources/
  source-han-sans/
    SourceHanSans-VF.ttf
    SourceHanSansSC-VF.ttf
    SourceHanSansTC-VF.ttf
    SourceHanSansHC-VF.ttf
    SourceHanSansK-VF.ttf
  Google_Sans_Flex/
    GoogleSansFlex-VariableFont_GRAD,ROND,opsz,slnt,wdth,wght.ttf
```

Upstream sources:

* Source Han Sans Variable fonts: <https://github.com/adobe-fonts/source-han-sans>
* Google Sans Flex Variable font: <https://fonts.google.com/specimen/Google+Sans+Flex>

This repository intentionally does not include these large upstream font files.
Download them from the upstream projects, place them in the layout shown above,
and then run:

```bash
python3 tools/check_sources.py
```

For maintainers who keep the Dream Han Sans source checkout next to this
repository, `tools/sync_upstreams.py` can copy the expected Source Han Sans
files, record the local Google Sans Flex file, write `sources/upstream-lock.json`,
and run the same source check:

```bash
python3 tools/sync_upstreams.py
```

The legacy entry point `python3 tools/import_sources.py` is kept as a
compatibility wrapper for the same sync workflow.

On GitHub Actions, `tools/download_upstreams.py` can download Source Han Sans
release assets. Google Sans Flex still needs to be placed in the layout above before
building.
