#!/usr/bin/env python3
"""
随机密钥生成器
支持生成多种类型的随机密钥
"""

import secrets
import string
import argparse
from typing import Optional


def generate_random_key(
    length: int = 32,
    use_hex: bool = False,
    use_base64: bool = False,
    use_alpha: bool = False,
    use_alnum: bool = False,
    exclude_ambiguous: bool = False
) -> str:
    """
    生成随机密钥

    Args:
        length: 密钥长度
        use_hex: 使用十六进制字符
        use_base64: 使用 Base64 字符
        use_alpha: 仅使用字母字符
        use_alnum: 使用字母和数字
        exclude_ambiguous: 排除易混淆字符 (0OIl1)

    Returns:
        生成的随机密钥
    """
    if use_hex:
        # 十六进制: 0-9, a-f
        return secrets.token_hex(length // 2)[:length].upper()
    elif use_base64:
        # Base64 字符
        import base64
        random_bytes = secrets.token_bytes(length)
        return base64.urlsafe_b64encode(random_bytes).decode('utf-8')[:length]
    elif exclude_ambiguous:
        # 排除易混淆字符: 0OIl1
        chars = '23456789ABCDEFGHJKMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz'
        return ''.join(secrets.choice(chars) for _ in range(length))
    elif use_alpha:
        # 仅字母
        chars = string.ascii_letters
        return ''.join(secrets.choice(chars) for _ in range(length))
    elif use_alnum:
        # 字母和数字
        chars = string.ascii_letters + string.digits
        return ''.join(secrets.choice(chars) for _ in range(length))
    else:
        # 默认: 使用所有可打印 ASCII 字符（排除空格）
        chars = string.ascii_letters + string.digits + '!@#$%^&*()_+-=[]{}|;:,.<>?'
        return ''.join(secrets.choice(chars) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(
        description='生成安全的随机密钥',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s                    # 生成默认32位随机密钥
  %(prog)s -l 64             # 生成64位密钥
  %(prog)s --hex             # 生成十六进制密钥
  %(prog)s --alnum           # 生成字母数字组合
  %(prog)s --exclude-ambiguous  # 生成无易混淆字符的密钥
  %(prog)s -n 5              # 生成5个密钥
        """
    )

    parser.add_argument(
        '-l', '--length',
        type=int,
        default=32,
        help='密钥长度 (默认: 32)'
    )

    parser.add_argument(
        '-n', '--count',
        type=int,
        default=1,
        help='生成密钥数量 (默认: 1)'
    )

    char_group = parser.add_mutually_exclusive_group()
    char_group.add_argument(
        '--hex',
        action='store_true',
        help='使用十六进制字符 (0-9, A-F)'
    )
    char_group.add_argument(
        '--base64',
        action='store_true',
        help='使用 Base64 字符'
    )
    char_group.add_argument(
        '--alpha',
        action='store_true',
        help='仅使用字母字符'
    )
    char_group.add_argument(
        '--alnum',
        action='store_true',
        help='使用字母和数字'
    )
    char_group.add_argument(
        '--exclude-ambiguous',
        action='store_true',
        help='排除易混淆字符 (0, O, I, l, 1)'
    )

    args = parser.parse_args()

    for i in range(args.count):
        key = generate_random_key(
            length=args.length,
            use_hex=args.hex,
            use_base64=args.base64,
            use_alpha=args.alpha,
            use_alnum=args.alnum,
            exclude_ambiguous=args.exclude_ambiguous
        )
        print(key)


if __name__ == '__main__':
    main()
