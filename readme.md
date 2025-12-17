# 运行
Python版本大于3.13

## 虚拟环境
```shell
python3 -m venv .venv
```

## 激活虚拟环境
```shell
source .venv/bin/activate
```

## 安装依赖库
```shell
pip install -r requirements.txt
```

## 运行程序

```shell
python app.py
```

# 部署
## 创建一个服务文件
`vim /etc/systemd/system/mcs_datarate.service`,内容如下：

```shell
[Unit]
Description=MCS DataRate APP

[Service]
ExecStart=/root/mcs_datarate/.venv/bin/python /root/mcs_datarate/app.py
WorkingDirectory=/root/mcs_datarate/
StandardOutput=inherit
StandardError=inherit
Restart=always

[Install]
WantedBy=multi-user.target
```

## 重新加载 systemd：
```shell
sudo systemctl daemon-reload
```

## 启动服务：
```shell
sudo systemctl start mcs_datarate
```

## 查看服务状态：
```shell
sudo systemctl status mcs_datarate

● mcs_datarate.service - MCS DataRate APP
     Loaded: loaded (/etc/systemd/system/mcs_datarate.service; disabled; preset: enabled)
     Active: active (running) since Wed 2025-11-12 20:22:57 CST; 14s ago
   Main PID: 2204696 (python)
      Tasks: 4 (limit: 9436)
     Memory: 79.6M (peak: 80.1M)
        CPU: 2.374s
     CGroup: /system.slice/mcs_datarate.service
             └─2204696 /root/mcs_datarate/.venv/bin/python /root/mcs_datarate/app.py

```

