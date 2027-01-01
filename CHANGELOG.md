# Changelog

Changes in each version of KHOA S-100 Viewer, newest first.
This file is written from the release notes when a release is published.

## 1.0.27 (2027-01-01)
### New Features
* Charts are now drawn with [OpenS100](https://github.com/S-100ExpertTeam/OpenS100).
* S-104 water levels are drawn as numbers. Turn them on in Settings. The Time panel steps through the records of the dataset.
* Feature and portrayal catalogues for S-123, S-125, S-411 and S-412 are shipped with the viewer, and S-122 is updated to 2.0.0. The Dataset Manager lists the shipped catalogues.
* New Layer asks for the product and for ISO 8211 or GML.
* Route planning with cross-track limits, a route check against the chart, and a sail along the route.
* Own ship and AIS targets are drawn on the chart.
* The list of the navigational warnings (S-124) that are open.
* Chart information and the feature list of a layer.
* Update files are applied to their cell.
* An interoperability catalogue (S-98, levels 1 and 2) can be opened and applied.
* S-102 depths can be coloured with a colour map, and a no-go area can be shown from the safety contour.
* The background under the charts can be switched in Settings.

### Improvements
* Closing or removing a layer with unsaved changes asks first.
* The last view is saved to `%LOCALAPPDATA%\KHOA S-100 Viewer`, not the install folder.
* GML datasets are read with positions as latitude, longitude.

### Bug Fixes
* Fixed S-128 datasets that were not drawn.
* Fixed a crash when an S-124 area feature was made.

## 1.0.26 (2026-12-13)
### New Features
* The installer now lets you choose the install folder. The default is `C:\Program Files\KHOA S-100 Viewer`. An upgrade offers the folder of the existing install.
* Dataset Manager: datasets, feature catalogues, portrayal catalogues and support files are installed into a System Database on this computer.
* S-100 Part 15 protected exchange sets can be decrypted.
* S-128, S-130 and S-131 are supported.

### Improvements
* The viewer is now a 64-bit application.
* Settings, the last view and working files are kept in `%LOCALAPPDATA%\KHOA S-100 Viewer`. Nothing is written to the install folder.
* XSLT portrayal no longer uses Microsoft XML Core 4.0.

### Bug Fixes
* Fixed a crash when loading an S-100 GML dataset on a computer without Microsoft XML Core 4.0.
* Fixed the display of complex attributes.
* Fixed garbled Korean text from feature catalogues.
* The catalogue select dialog now shows the product id and version.
* ESC now clears the pick highlight wherever the focus is.

## 1.0.25 (2025-06-16)
### Bug fixes
* Fixed an issue with rendering maps

## 1.0.24
### Improvements
* S-124 2.0.0 (in Approval Process stage) has been updated.

## 1.0.23 (2023-11-02)
### Improvements
* Now support dataCodingFormat = 8 (StationwiseFixedStations) of S-104 & S-111.

## 1.0.21 (2021-02-09)
### Fix
* Now support Korean in the path of H5 files.

## 1.0.20
### New Features
* Now select time of S-104, S-111.

### Improvements
* Now support S-104 1.1.0

## 1.0.19
### Bug Fixes
* Fixed bugs related to pick report.
* To use pick report, select a layer before click a feature.

## 1.0.18
### Bug Fixes
* Fixed bugs related to S-102.

## 1.0.17
### New Features
* Now pick all information types in a dataset. (Pick report with Alt key)

## 1.0.16
### New Features
* Now turn on or off information of all layers at once.

### Bug Fixes
* nodata error of S-102 2.1.0.

## 1.0.15
### Improvements
* Now support S-102 2.1.0

## 1.0.14
### Bug Fixes
* Now support the rotation of symbol on the line.

## 1.0.13
### Bug Fixes
* Fixed an issue with rotation of symbols in S-100 GML Datasets.

## 1.0.12
### New Features
* Now edit S-10x GML using the menu of the ribbon [Home - Edit].

## 1.0.11
### Improvements
* Improved S-100 GML Curve compatibility.

## 1.0.10
### New Features
* Support for route planning.
* RTZ format is supported(read only).
* GML format is supported(read & write).

## 1.0.9
### New Features
* If S-111 Data type is Regularly Grid, Support Thinning Algorithm.

### Improvements
* Improved S-101 rendering performance.

## 1.0.8
### New Features
* The INFORM01 Symbol can be turn off in a settings.

### Bug Fixes
* Fixed an issue with a interior ring of S-100 GML.

## 1.0.7
### Improvements
* Improve rendering performance.
* Change a S-102 FC version to 2.0.0

### Bug Fixes
* Autoselection (FC/PC) is saved.

## 1.0.6
### New Features
* Information Association of vector records is available in the Vector Information window.
* Null values of S-111 can be displayed.

### Bug Fixes
* Fixed an issue with S-101 Full Sector Mode.
* Fixed an issue with a type of S-101 light stroke.
* S-102 is now rendered according to settings of safety depth.

## 1.0.5
* Fix the font size for TextInstruction
* Fix the type of stroke on lights
* Fix the some badly represented area.

## 1.0.4
* Add version information to title bar & installer

## 1.0.3
* S-101(FR) Compatibility

## 1.0.2
* S-102 Compatibility
