# CGAssistant

![](img/logo.png)

[中文说明](READMECN.md)

CGAssistant is a helper for you to play CrossGate with highly automated game experience.

## Warning

This project is only for academic purposes, commercial use is prohibited.

You are prohibited to publish this project elsewhere than GitHub.

However we make no promises to your game accounts and so you have to use this project at your own risk, including taking any damage to your accounts from scripts and binaries.

This project is licensed under MIT License, however if it is otherwise stated before, the latter shall prevail.

## Links

[Source Code](https://github.com/hzqst/CGAssistant)

[Scripts](https://github.com/hzqst/CGAssistantJS)

[Download](https://github.com/hzqst/CGAssistant/releases)

[Wiki](https://github.com/hzqst/CGAssistant/wiki)

## Build Requirement

1. [Visual Studio 2019, with vc142 toolset, with Windows SDK](https://visualstudio.microsoft.com/)

2. [QT 5.15 win32 (x86) for msvc2019, with QtCreator](https://www.qt.io/download)

3. [NodeJS v20.11.1 LTS (32-bit)](https://nodejs.org/)

4. [node-gyp](https://www.npmjs.com/package/node-gyp)

## Build Instruction

Let's assume that you have all requirements installed correctly.

1. Add `Qt5.**\Tools\QtCreator\bin\`, `Qt5.*\5.**\msvc20**\bin\` and `Qt5.**\Tools\QtCreator\bin\jom` (if this folder exists) to your system environment variable "PATH" just like what is mentioned in the snapshot below.

![](img/1.png)

2. Run `init-dep.bat`, wait until all required submodules / dependencies are pulled. (this may takes couple of minutes, depending on your network connection and download speed)

3. Run `build-boost.bat`, wait until all boost static libs are generated. (this may takes couple of minutes, depending on your CPU performance)

4. Run `build-CGAHook.bat`, wait until `CGAHook.dll` is generated under `build` directory.

5. Run `build-qhttp.bat`, wait until `qhttp.dll` generated under `build` directory.

6. Run `build-CGAssistant.bat`, wait until `CGAssistant.exe` generated under `build` directory.

7. Run `build-nodegyp.bat`, wait until `node_cga.node` generated under `build/Release` directory.

8. Run `windeploy.bat`

Now you have all compiled binaries copied into `build` directory if no error occured.

## Offline metadata check

From the repository root, run `python3 tools/check_metadata.py` (or
`py -3 tools/check_metadata.py` on Windows). This optional check uses only the
Python 3 standard library. It validates the JSON object in `CGANode/package.json`
and the XML syntax and root elements of the Visual Studio projects/filters and
Qt UI, resource and translation files. Missing input groups or invalid files
produce a nonzero exit code. It does not install dependencies, build binaries,
load the native addon, start the application or connect to any service.

This is a static check, not a replacement for the Windows/x86 build or runtime
tests. Linux does not provide the MSVC/Windows SDK toolchain required above.
`CGANode/package.json` currently defines `npm test` as `node cgaapi.js`, but
`CGANode/cgaapi.js` is absent from this checkout, so the default test fails.
The metadata check does not validate that entry point or change that result.

Review setup scripts before using them: `init-dep.bat` downloads dependencies,
`build-nodegyp.bat` installs `nan@latest` and changes dependency state, and the
GitHub workflows also package and publish releases. They are not offline checks.
The English README and Windows CI specify Qt 5.15/MSVC 2019; the Chinese build
requirements still list Qt 5.12/MSVC 2017, and `build-CGAHook.bat` specifies v141
while CI specifies v142. Resolve these differences for the intended Windows
target before a full build; the metadata check cannot establish compatibility.
