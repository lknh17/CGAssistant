# CGAssistant

![](img/logo.png)

[ENGLISH README](README.md)

CGAssistant 是一个免费开源的用于游戏“CrossGate”的自动化程序。

## 特别声明

本项目仅供学习交流，禁止用于商业用途。

本项目内的所有资源文件和程序，禁止在 GitHub 以外的任何地方进行转载或发布。

使用者必须自己对使用后果负责，包括但不限于由项目中的任何程序问题导致的任何游戏账号及虚拟资产损失或损害。

本项目遵循 MIT 协议，如果本特别声明与 MIT 协议有冲突之处，以本特别声明为准。

您使用或者复制了该项目中的任何代码或程序，则视为已接受此声明，请仔细阅读。

您在本声明未发出之时点使用或者复制了本仓库且本人制作的任何代码或项目且此时还在使用，则视为已接受此声明，请仔细阅读。

## 链接

[源码](https://github.com/hzqst/CGAssistant)

[脚本](https://github.com/hzqst/CGAssistantJS)

[下载](https://github.com/hzqst/CGAssistant/releases)

[使用攻略](https://github.com/hzqst/CGAssistant/wiki)

## 编译前置需求

1. [Visual Studio 2019, 和 vc142 工具集, 和 Windows SDK](https://visualstudio.microsoft.com/)

2. [QT 5.12 for msvc2017, 32位版本 (x86), 以及 QtCreator](https://www.qt.io/download)

3. [NodeJS v20.11.1 LTS (32位)](https://nodejs.org/)

4. [node-gyp](https://www.npmjs.com/package/node-gyp)

## 编译

假设你已经成功安装了所有的前置需求

1. 把`Qt5.**\Tools\QtCreator\bin\`, `Qt5.*\5.**\msvc20**\bin\` and `Qt5.**\Tools\QtCreator\bin\jom` (如果该目录存在的话) 添加到你的系统环境变量 "PATH" 中，就如下图所示的那样。如果不知道如何添加环境变量请自行上网搜索解决方法。

![](img/1.png)

2. 运行 `init-dep.bat`, 等待所有子模块和依赖项目下载完成。 (这一步可能需要花费几分钟时间, 具体取决于你的网速，如果速度很慢或者下载出错请自行尝试科学上网)

3. 运行 `build-boost.bat`, 等待boost的所有静态库编译完成。 (这一步可能需要花费数十分钟时间，具体取决于你的CPU性能)

4. 运行 `build-CGAHook.bat`, 等待 `CGAHook.dll` 生成成功后会自动复制到 `build` 目录下。

5. 运行 `build-qhttp.bat`, 等待 `qhttp.dll` 生成成功后会自动复制到 `build` 目录下。

6. 运行 `build-CGAssistant.bat`, 等待 `CGAssistant.exe` 生成成功后会自动复制到 `build` 目录下。

7. 运行 `build-nodegyp.bat`, 等待 `node_cga.node` 生成成功后会自动复制到 `build/Release` 目录下。

8. 运行 `windeploy.bat`

如果没有错误发生，那么所有编译好的二进制文件应该都会在 "build" 目录下。

## 离线元数据检查

在仓库根目录运行 `python3 tools/check_metadata.py`（Windows 可用
`py -3 tools/check_metadata.py`）。该可选检查仅使用 Python 3 标准库，验证
`CGANode/package.json` 的 JSON 对象，以及 Visual Studio 项目/过滤器文件、
Qt 界面、资源和翻译文件的 XML 语法与根元素。缺少输入文件组或文件无效时返回
非零退出码。它不安装依赖、不构建二进制、不加载原生扩展、不启动应用或连接服务。

这是静态检查，不能替代 Windows/x86 构建或运行时测试。Linux 不提供上述构建
所需的 MSVC/Windows SDK 工具链。`CGANode/package.json` 当前将 `npm test`
定义为 `node cgaapi.js`，但本检出中没有 `CGANode/cgaapi.js`，因此默认测试失败。
元数据检查不验证这个入口，也不改变该结果。

使用前应检查初始化和构建脚本：`init-dep.bat` 会下载依赖，`build-nodegyp.bat`
会安装 `nan@latest` 并改变依赖状态，GitHub 工作流还包含打包和发布操作，均不属于
离线检查。英文 README 和 Windows CI 指定 Qt 5.15/MSVC 2019，中文编译需求仍为
Qt 5.12/MSVC 2017；`build-CGAHook.bat` 指定 v141，而 CI 指定 v142。完整构建前
需按目标 Windows 环境核对这些差异，元数据检查不能证明工具链兼容性。
