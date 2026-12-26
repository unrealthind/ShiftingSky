# Sources and acknowledgements

## Measurements

This work has made use of data from the European Space Agency (ESA) mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

- [Gaia Collaboration, DR3 summary](https://doi.org/10.1051/0004-6361/202243940) · [Gaia Archive](https://gea.esac.esa.int/archive/) · [Selection query](viewer/query.adql). We selected 10,000 bright records with positive parallaxes, proper motions and radial velocities. The packer requires parallax greater than ten times its quoted error and removes Gaia candidates within five arcseconds of a retained XHIP direction at J2016.0. This is an approximate position match, not definitive identification. 4,144 Gaia records remain.
- Anderson & Francis (2012), [XHIP: An Extended Hipparcos Compilation](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=V/137D), via the VizieR catalogue access tool, CDS, Strasbourg, France. The V < 6.51 sample contains 8,870 entries. We retain 8,633 with positive parallax and listed radial velocity, without cutting on radial velocity grade. Some measurements are uncertain. Directions are advanced from J1991.25 to J2016.0.

The packed records in `viewer/tracks.txt` are base64-encoded little-endian float32 rows: x, y, z (parsecs), vx, vy, vz (parsecs per million years), apparent magnitude, colour proxy. V and Gaia G are mixed; the Gaia colour proxy is 0.75 × BP−RP. Values are for visualisation, not precision astrometry. Original catalogue terms apply independently of the software licence.

## Constellations and software

- Line patterns in `viewer/figures.json` are adapted from [Stellarium’s Modern sky culture](https://github.com/Stellarium/stellarium/tree/master/skycultures/modern), Stellarium team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). We map HIP identifiers to track indices, calculate centres, and skip segments with missing endpoints (HIP 30665 and 33165). Adapted patterns and gallery visuals incorporating them are shared under CC BY-SA 4.0.
- [webm-muxer 5.1.4](https://github.com/Vanilagy/webm-muxer) by Vanilagy, [MIT](viewer/webm/LICENSE). Modified to include the final frame in silent constant-frame-rate export durations.
- [mp4-muxer 5.2.2](https://github.com/Vanilagy/mp4-muxer) by Vanilagy, [MIT](viewer/package/LICENSE). The distribution includes the upstream licence.
- Original application code: GPL-3.0-only. No footage or audio from the inspiration video is bundled.

## Optional catalogue preparation

The studio builds from the packed files. To experiment with a new selection, use a separate checkout and install NumPy. Repacking can change star ordering; rebuild line indices too.

```sh
mkdir -p data/bright data/gaia
curl -fsSG https://gea.esac.esa.int/tap-server/tap/sync -d REQUEST=doQuery -d LANG=ADQL -d FORMAT=csv --data-urlencode QUERY@viewer/query.adql -o data/gaia/gaia_dr3.csv
curl -fsSL 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/137D/XHIP&-out.all&Vmag=%3C6.51&-out.max=unlimited' | gzip > data/bright/xhip.tsv.gz
curl -fsSL https://raw.githubusercontent.com/Stellarium/stellarium/master/skycultures/modern/index.json -o viewer/modern.json
python3 pack.py
python3 viewer/figures.py
python3 viewer/build.py
```

Upstream files and query tie ordering can change. The checked-in packed data are the reference for this build.