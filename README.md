## 1. 查看索引
main.py

## 2. 抽取字体
有两种方案：
### 1. 一步到位生成woff2
```
pyftsubset PingFang.ttc \
  --font-number=0 \
  --unicodes=U+2018,U+2019,U+201C,U+201D \
  --flavor=woff2 \
  --output-file=PingFangQuote.woff2
```

### 2. 分三步
获取ttx文件
```
ttx -y <index> <ttcFile> -d dist
```

获取otf文件
```
ttx <ttxFile>
```

生成woff2文件
```
pyftsubset PingFang.otf \
  --font-number=0 \
  --unicodes=U+2018,U+2019,U+201C,U+201D \
  --flavor=woff2 \
  --output-file=PingFangQuote.woff2
```

