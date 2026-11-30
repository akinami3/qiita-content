---
title: 【図解】scpコマンドの書き方が毎回混乱するので図解する
tags:
  - Bash
  - Linux
  - Ubuntu
  - shell
private: false
updated_at: '2024-06-23T22:30:48+09:00'
id: 2b64aabfaf021acc51bf
organization_url_name: null
slide: false
ignorePublish: false
posting_campaign_uuid: 16baee61b1d8bd4aac5a
agreed_posting_campaign_term: true
---
お疲れ様です。秋並です。

scpコマンドでリモートマシンとファイルのやり取りをすることがたまにあるのですが、たまにしか使わないので、**どっちの書き方が「ローカル→リモート」で「リモート→ローカル」なのか毎回一瞬分からなくなります**。

そこで、本記事では図解で説明することでどっちかどっちであるかをぱっと見で分かるようにしたいと思います。

# 「リモートのファイル」をローカルにコピーする
「リモートのファイル」をローカルにコピーするのは以下コマンドになります。

なお、ディレクトリごとコピーしたい場合は`-r`オプションをつける必要があります。

```bash
scp remote@192.168.OOO.OOO:~/hoge2/hoge.txt ~/hoge1
```

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/2030125/34a6546d-1c91-435d-8220-5c6ccfc9dbc8.png)


# 「ローカルのファイル」をリモートにコピーする

「ローカルのファイル」をリモートにコピーするのは以下コマンドになります。

なお、ディレクトリごとコピーしたい場合は`-r`オプションをつける必要があります。

```bash
scp ~/hoge1/hoge.txt remote@192.168.OOO.OOO:~/hoge2/
```

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/2030125/df63e6f0-3f44-d621-011c-53f197c4344c.png)

# 参考サイト
- [scpコマンド](https://qiita.com/chihiro/items/142ebe6980a498b5d4a7)
