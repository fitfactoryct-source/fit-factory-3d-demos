# Fit Factory 3D exercise demos

3D exercise demos used by the Fit Factory app, served from GitHub Pages at `/data`.

This is a copy of [talktofit-3d-exercises](https://github.com/cihataykas/talktofit-3d-exercises) by Mustafa Cihat Aykaş,
under the MIT License ([LICENSE](LICENSE)). Where each part comes from: [PROVENANCE.md](PROVENANCE.md).
The file format: [docs/FORMAT.md](docs/FORMAT.md).

The gym machines and benches (`data/equipment/gym-*`) come from [gym3d](https://github.com/devteamdrew/gym3d) by devteamdrew,
also MIT: [data/equipment/gym3d-LICENSE.txt](data/equipment/gym3d-LICENSE.txt).

## Our additions

New movements are written as code in [motions/sets/z_fitfactory.py](motions/sets/z_fitfactory.py) and
`motions/sets/zz_ff_A.py` to `zz_ff_D.py` (about 260 more), in the same style as the other sets, and built with the
same tools. `motions/mistakes.py` has two changes: a negative pull-up gets the assisted pull-up mistakes (no leg kick), and four of our movements skip the "leaning back at the top" mistake, which pushed the body into the equipment.

```bash
pip install numpy          # numba is optional and makes builds faster
python motions/build.py kettlebell-curl-and-press
python motions/check.py kettlebell-curl-and-press
```

The movements are calculated from key poses, not recorded from a person. This is not medical advice.
