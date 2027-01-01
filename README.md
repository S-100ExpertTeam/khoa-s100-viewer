<!-- latest-release:start -->
# Latest release
**[KHOA S-100 Viewer 1.0.27](https://github.com/S-100ExpertTeam/khoa-s100-viewer/releases/tag/v1.0.27)** was released on 2027-01-01.

Download the installer from the [latest release](https://github.com/S-100ExpertTeam/khoa-s100-viewer/releases/latest).
Changes in each version are listed in [CHANGELOG.md](CHANGELOG.md).
<!-- latest-release:end -->

# KHOA S-100 Viewer

**English** | [한국어](README.ko.md) | [Web page](https://s-100expertteam.github.io/khoa-s100-viewer/)

KHOA S-100 Viewer is a free Windows program that opens and displays datasets of the IHO S-100 standard: electronic navigational charts, bathymetry, water levels, surface currents, navigational warnings and more. It was made by the Korea Hydrographic and Oceanographic Agency (KHOA) to check and test S-100 data and catalogues.

![KHOA S-100 Viewer showing an S-101 electronic navigational chart](docs/images/chart-s101.png)

The charts are read, portrayed and drawn with **[OpenS100](https://github.com/S-100ExpertTeam/OpenS100)**, the open-source S-100 library of the S-100 Expert Team.

This repository distributes the program. It holds the installer (under [Releases](https://github.com/S-100ExpertTeam/khoa-s100-viewer/releases)), the user manual and the list of changes.

## Download and install

1. Open the [latest release](https://github.com/S-100ExpertTeam/khoa-s100-viewer/releases/latest) and download `KHOA.S-100.Viewer.<version>.-.Installer.exe` from **Assets**.
2. Run the installer. Windows asks for administrator permission.
3. Choose the install folder. The default is `C:\Program Files\KHOA S-100 Viewer`. When you upgrade, the installer offers the folder of the existing install.
4. Choose whether to create a desktop shortcut, then select **Install**.
5. Select **Finish**. The viewer starts if **Launch KHOA S-100 Viewer** is ticked.

To upgrade, run the new installer over the existing install. Your settings are kept.

### System requirements

| | |
|---|---|
| Operating system | 64-bit Windows |
| Memory | 2 GB or more |
| Disk space | 1 GB or more |

If the viewer does not start, install the [Microsoft Visual C++ Redistributable for Visual Studio 2015-2022 (x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe) and try again.

## Run

- Start **KHOA S-100 Viewer** from the Start menu or the desktop shortcut.
- Or run `bin\KHOA S-100 Viewer.exe` in the install folder.

The viewer opens with a world base map. Settings, the last view and working files are kept in `%LOCALAPPDATA%\KHOA S-100 Viewer`. Nothing is written to the install folder.

## Open a dataset

1. Select **Open** in the **Layer** group of the ribbon.
2. Choose a dataset file: ISO/IEC 8211 (`.000`), GML (`.gml`) or HDF5 (`.h5`).
3. The viewer picks the feature catalogue and portrayal catalogue of the product and draws the dataset. If more than one catalogue fits, choose one in the dialog. It shows the product ID and version of each.
4. Select **Zoom to Layer** to move the map to the dataset.

To see what a feature is, select the layer in the Layer Manager and then select the feature on the map. Its attributes, geometry and related objects appear in the side panels.

## What you can do

### View

- Move the map by dragging, and zoom with the mouse wheel, the **Zoom In** and **Zoom Out** buttons, or **Zoom Area**.
- Go to a latitude and longitude that you type in.
- Turn the world base map on and off.
- See the position of the pointer and the display scale.

### Layers

- Open several datasets at once, each as a layer.
- Turn layers on and off, change their drawing order, and close them.
- Read the dataset identification of a layer: product, edition, encoding and more.

### Feature information

- Select a feature to read its attributes, including complex attributes.
- Read the vector information of a feature: points, curves, surfaces and their associations.
- See the features and information types related to the selected object.
- List the features that have no geometry and the information types of a dataset, and read them.
- Hold Alt while selecting to pick the information types of a dataset as well.

### Measure

- Measure a distance or an area on the map.

### Gridded data

- S-102 bathymetry is shaded with the safety depth of the settings.
- S-104 water levels and S-111 surface currents can be shown for the time you select.

![S-111 surface currents drawn as arrows](docs/images/currents-s111.png)

### Dataset Manager

- Install datasets, feature catalogues, portrayal catalogues and support files into a System Database on your computer.
- Decrypt exchange sets protected with S-100 Part 15.

### Settings

- Mariner settings of the chart display, such as the safety depth and contours, and which symbols and text are shown.

## Supported products

| Product | Name | Format |
|---|---|---|
| S-101 | Electronic Navigational Chart | ISO/IEC 8211 |
| S-102 | Bathymetric Surface | HDF5 |
| S-104 | Water Level Information for Surface Navigation | HDF5 |
| S-111 | Surface Currents | HDF5 |
| S-122 | Marine Protected Areas | GML |
| S-123 | Marine Radio Services | GML |
| S-124 | Navigational Warnings | GML |
| S-127 | Marine Traffic Management | GML |
| S-128 | Catalogue of Nautical Products | GML |
| S-130 | Polygonal Demarcations of Global Sea Areas | GML |
| S-131 | Marine Harbour Infrastructure | GML |

The feature catalogues and portrayal catalogues of these products are installed with the viewer. Other catalogues can be added in the Dataset Manager.

Many S-100 product specifications are still being written. A dataset made for a different version of a product than the installed catalogue may not be drawn in full.

## Screenshots

**S-102**

![S-102 bathymetric surface, coloured by depth](docs/images/bathymetry-s102.png)

**S-104**

![S-104 water levels, shown as values at a chosen time](docs/images/waterlevel-s104.png)

**S-124**

![S-124 navigational warning with its area](docs/images/warning-s124.png)

**S-128**

![S-128 catalogue of nautical products, coverage over the base map](docs/images/catalogue-s128.png)

## Documents

- User Manual: [English](Documents/User%20Manual%20-%20EN.pdf), [Korean](Documents/User%20Manual%20-%20KR.pdf)
- [CHANGELOG.md](CHANGELOG.md): changes in each version

## Uninstall

Open **Settings > Apps > Installed apps** in Windows, find **KHOA S-100 Viewer** and select **Uninstall**. To remove your settings as well, delete the folder `%LOCALAPPDATA%\KHOA S-100 Viewer`.

## Problems and questions

Add an issue in the [Issues](https://github.com/S-100ExpertTeam/khoa-s100-viewer/issues) tab. It helps to say the version of the viewer, the product and version of the dataset, and what you did before the problem appeared.

## License

KHOA S-100 Viewer is released under the [LGPLv3](LICENSE.TXT).

## Project participants

- [Korea Hydrographic and Oceanographic Agency (KHOA)](https://www.khoa.go.kr/eng/)
- [Korea Research Institute of Ships and Ocean (KRISO)](https://www.kriso.re.kr/eng/)
- THE PROST Inc. (~2021)
- [BLUEMAP Inc.](https://www.bluemap.dev) (2022~)
