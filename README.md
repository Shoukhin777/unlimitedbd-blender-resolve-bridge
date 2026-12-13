# UnlimitedBD Blender Resolve Bridge

Created and owned by Shoukhin.

Verify a rendered Blender media handoff and import a complete, hash-verified local image sequence into an explicitly selected Resolve project.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use the fixture for a plan. Populate manifest digests from independently verified Blender output. Run --directory FRAME_DIRECTORY to verify the files. For actual import in a new scratch Resolve project with the matching name, enable external scripting according to your installed Resolve documentation, configure the vendor module on PYTHONPATH, and run --directory FRAME_DIRECTORY --import-media. Review Resolve's image-sequence import convention for your installed version; a successful call alone does not certify frame decoding.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Flat numbered PNG or EXR sequence, first/last frame, exact trusted SHA-256 manifest, and optional operator-selected render directory.

Output: Verified sequence manifest and optional Resolve ImportMedia request with StartIndex and EndIndex.

Limitations: No Blender or Resolve installation bundled. Import is an explicit mutation of the current Media Pool in a dedicated operator-approved scratch project; no editing of existing clips or production project. No color conversion, proxy sync or EXR decoding. Trusted stable directory and source files required. Max 1000 frames and 64 GiB total. No retry after ambiguous import.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Blender #DavinciResolve #Openexr #ImageSequence #MediaPool #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
