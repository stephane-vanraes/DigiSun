
# Introduction
## DigiSun: a software to transform sunspot drawings into exploitable data
It allows to scan drawings, extract its information and store it in a database.
Copyright (C) 2019 Sabrina Bechet at Royal Observatory of Belgium (ROB)

This file is part of DigiSun.

DigiSun is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

DigiSun is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with DigiSun.  If not, see <https://www.gnu.org/licenses/>.

---------------

# Requirements and Installation
To run this version of Digisun, you will need:
* **Python 3.x** (tested on 3.9.1)
* **PIP** (should be installed automatically with Python)

Which can be downloaded and installed from https://www.python.org. <br />
You will also need the following libraries:

* pyqt5=5.9.2 `conda install pyqt=5`
* pymysql=1.0.2
* configparser=5.0.2
* numpy=1.19.2
* pillow=8.1.1
* shapely=1.7.1

Which can be installed with PIP in a shell with the command:

`pip install pyqt5 pymysql configparser numpy pillow shapely`

**Note:** make sure you're installing packages for Python 3 and not 2, you can check this with:

`pip --version`

which should output something like:

`pip 20.3.1 from /usr/lib/python3.9/site-packages/pip (python 3.9)`

If you haven't already, clone this repository:

`git clone https://gitlab.com/locarno/digisun_2018.git`

# Running Digisun
After the installation of Python 3, Digisun and its dependencies (libraries), the program can be run in its folder (the one you cloned) as follows:

`python3 digisun.py`

Make sure you configure the settings for your use case in the file in `digisun_2018/data/digisun.ini`.

# Configuration file (data/digisun.ini)
The `data/digisun.ini` file is read by [configuration.py](configuration.py) and holds four sections. It is not committed with real values (see `.gitignore`) — copy the template below and fill it in for your site.

```ini
[drawings]
path =
prefix =
suffix =
extension =
filename_structure =
directory_structure =

[analyse]
group_extra1 =
group_extra2 =
group_extra3 =
level =
group_number = 0

[scanner]
dpi = 300
width = 28.2
height = 36.0
left = 0.0
top = 0.0
format = png

[database]
host =
user =
passwd =
name =
port = 3306
```

**`[drawings]`** — where scanned drawings are archived and how their filenames/subdirectories are built:
* `path` — root directory of the drawing archive.
* `prefix` / `suffix` — text glued before/after the timestamp in each filename (e.g. `prefix=usd` for USET drawings, `prefix=loc-d` for Locarno drawings).
* `extension` — file extension, without the leading dot separator (e.g. `jpg`, `JPG`).
* `filename_structure` — either `YYYYmmddHHMM` or `YYYYmmdd`, selecting the `strftime` pattern used to name files.
* `directory_structure` — either `YYYY/mm`, `YYYY`, or empty, selecting the subdirectory layout under `path`.

**`[analyse]`** — level of detail captured during drawing analysis:
* `level` — historically stored as the literal string `['group', 'dipole', 'area']` (a stringified Python list); the code only checks substring membership (e.g. `'area' in self.config.level`), so any combination of `group`, `dipole`, `area` works.
* `group_extra1` / `group_extra2` / `group_extra3` — labels for optional extra per-group fields (e.g. `group_extra1=weighted`); leave empty to disable.
* `group_number` — `1` enables manual editing of the group number field in the UI, `0` disables it.

**`[scanner]`** — physical scan parameters (only used with an EPSON scanner via `epsonscan2`):
* `dpi` — scan resolution.
* `width` / `height` — scan area size in cm (28.2 x 36.0 matches the standard sunspot drawing template).
* `left` / `top` — scan area offset in cm.
* `format` — image format written by the scanner (`png` or `JPEG`).

**`[database]`** — MySQL connection used to store extracted data:
* `host`, `user`, `passwd`, `name` — connection credentials and schema name.
* `port` — defaults to `3306`.
