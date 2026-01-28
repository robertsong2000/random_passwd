# 随机密钥生成器

一个简单而安全的命令行工具，用于生成各种类型的随机密钥。

## 特性

- 使用 Python `secrets` 模块生成密码学安全的随机数
- 支持多种字符集（十六进制、Base64、字母数字等）
- 可自定义密钥长度和数量
- 可排除易混淆字符（如 `0`、`O`、`I`、`l`、`1`）

## 依赖

仅需 Python 3.6+，无需额外依赖包。

## 安装

```bash
# 克隆或下载脚本
chmod +x random_keygen.py
```

## 使用方法

### 基本用法

```bash
# 生成默认32位随机密钥
python3 random_keygen.py

# 生成指定长度的密钥
python3 random_keygen.py -l 64

# 生成多个密钥
python3 random_keygen.py -n 5
```

### 字符集选项

```bash
# 十六进制字符 (0-9, A-F)
python3 random_keygen.py --hex

# Base64 字符
python3 random_keygen.py --base64

# 仅字母字符
python3 random_keygen.py --alpha

# 字母和数字
python3 random_keygen.py --alnum

# 排除易混淆字符 (0, O, I, l, 1)
python3 random_keygen.py --exclude-ambiguous
```

### 组合示例

```bash
# 生成3个16位十六进制密钥
python3 random_keygen.py --hex -l 16 -n 3

# 生成20位无易混淆字符的密钥
python3 random_keygen.py --exclude-ambiguous -l 20

# 生成48位字母数字密钥
python3 random_keygen.py --alnum -l 48
```

## 命令行参数

| 参数 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--length` | `-l` | 密钥长度 | 32 |
| `--count` | `-n` | 生成数量 | 1 |
| `--hex` | | 使用十六进制字符 | |
| `--base64` | | 使用 Base64 字符 | |
| `--alpha` | | 仅使用字母字符 | |
| `--alnum` | | 使用字母和数字 | |
| `--exclude-ambiguous` | | 排除易混淆字符 | |
| `--help` | `-h` | 显示帮助信息 | |

## 安全性说明

本脚本使用 Python 标准库的 `secrets` 模块，该模块专门为生成密码学安全的随机数而设计，适用于：

- API 密钥生成
- 密码生成
- Token 生成
- 会话 ID 生成
- 其他安全敏感场景

**注意**: 请勿使用 `random` 模块处理安全相关的随机数生成。

## 许可证

MIT License
