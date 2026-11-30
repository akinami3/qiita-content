---
title: ubuntuですぐにシャットダウンする方法
tags:
  - Linux
  - Ubuntu
private: false
updated_at: '2024-06-20T23:45:37+09:00'
id: ada95b72e43a36eeebc1
organization_url_name: null
slide: false
ignorePublish: false
posting_campaign_uuid: 16baee61b1d8bd4aac5a
agreed_posting_campaign_term: true
---
お疲れ様です。秋並です。

ubuntuでは、`shutdown`コマンドでシャットダウンできますが、オプションがないとコマンドが実行されてから実際にシャットダウンされるまで一定時間かかります。

<br>

以下のコマンドを実行すると、時間を待たずにシャットダウンが実行されます。

```bash
sudo shutdown -h now
```
