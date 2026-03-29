# 文件转换工具 - 打包说明

## 打包步骤

1. 安装Python依赖：
```bash
pip install -r requirements.txt
```

2. 安装PyInstaller：
```bash
pip install pyinstaller
```

3. 运行打包脚本：
```bash
build.bat
```

4. 打包完成后，exe文件位于：
```
dist/FileConverter.exe
```

## 注意事项

- 如果需要自定义图标，请准备一个icon.ico文件放在项目根目录
- 打包后的exe文件可以直接复制到任何Windows系统使用
- 无需安装Python环境

## 依赖说明

- openpyxl: 处理xlsx文件
- xlrd: 处理xls文件
- python-docx: 处理docx文件
- pywin32: 处理doc文件（需要系统有Word）
- chardet: 自动检测文件编码

## 测试

打包完成后，可以测试：
1. 拖拽Excel文件到exe上
2. 拖拽Word文件到exe上
3. 批量拖拽多个文件
4. 检查转换后的文件是否正确
5. 检查log文件夹中的错误日志