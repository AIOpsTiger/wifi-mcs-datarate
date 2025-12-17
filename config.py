# WiFi MCS速率计算器配置文件

# 定义不同协议的全局变量
protocol_params = {
    '11a': {'max_mcs': 6, 'gi_options': [0.8], 'max_nss': 1, 'max_bw': 20},
    '11g': {'max_mcs': 6, 'gi_options': [0.8], 'max_nss': 1, 'max_bw': 20},
    '11n': {'max_mcs': 7, 'gi_options': [0.8, 0.4], 'max_nss': 4, 'max_bw': 40},
    '11ac': {'max_mcs': 9, 'gi_options': [0.8, 0.4], 'max_nss': 8, 'max_bw': 160},
    '11ax': {'max_mcs': 11, 'gi_options': [3.2, 1.6, 0.8], 'max_nss': 8, 'max_bw': 160},
    '11be': {'max_mcs': 13, 'gi_options': [3.2, 1.6, 0.8], 'max_nss': 16, 'max_bw': 320},
    '11bn': {'max_mcs': 23, 'gi_options': [3.2, 1.6, 0.8], 'max_nss': 16, 'max_bw': 320}
}

# 定义MCS调制方案和编码率
modulation_coding = {
    0: {'modulation': 'BPSK', 'coding_rate': '1/2'},
    1: {'modulation': 'QPSK', 'coding_rate': '1/2'},
    2: {'modulation': 'QPSK', 'coding_rate': '3/4'},
    3: {'modulation': '16-QAM', 'coding_rate': '1/2'},
    4: {'modulation': '16-QAM', 'coding_rate': '3/4'},
    5: {'modulation': '64-QAM', 'coding_rate': '2/3'},
    6: {'modulation': '64-QAM', 'coding_rate': '3/4'},
    7: {'modulation': '64-QAM', 'coding_rate': '5/6'},
    8: {'modulation': '256-QAM', 'coding_rate': '3/4'},
    9: {'modulation': '256-QAM', 'coding_rate': '5/6'},
    10: {'modulation': '1024-QAM', 'coding_rate': '3/4'},
    11: {'modulation': '1024-QAM', 'coding_rate': '5/6'},
    12: {'modulation': '4096-QAM', 'coding_rate': '3/4'},
    13: {'modulation': '4096-QAM', 'coding_rate': '5/6'},
    # 17: {'modulation': 'QPSK', 'coding_rate': '2/3'},    # wifi8
    # 19: {'modulation': '16-QAM', 'coding_rate': '2/3'},  # wifi8
    # 20: {'modulation': '16-QAM', 'coding_rate': '5/6'},  # wifi8
    # 23: {'modulation': '256-QAM', 'coding_rate': '2/3'}, # wifi8

}

# 定义不同协议的子载波数量
subcarrier_counts = {
    '11a': {20: 48},
    '11g': {20: 48},
    '11n': {20: 52, 40: 108},
    '11ac': {20: 52, 40: 108, 80: 234, 160: 468},
    '11ax': {20: 234, 40: 468, 80: 980, 160: 1960, 320: 3920},
    '11be': {20: 234, 40: 468, 80: 980, 160: 1960, 320: 3920},
    '11bn': {20: 234, 40: 468, 80: 980, 160: 1960, 320: 3920}
}

# 定义每种调制方式的每符号比特数
bits_per_symbol_map = {
    'BPSK': 1,
    'QPSK': 2,
    '16-QAM': 4,
    '64-QAM': 6,
    '256-QAM': 8,
    '1024-QAM': 10,
    '4096-QAM': 12
}

# 定义页面 css
main_css = """
    .gradio-container .footer {
        display: none !important;
    }
    .gradio-container .gradio-footer {
        display: none !important;
    }
    .gradio-container footer {
        display: none !important;
    }
    .gradio-container .footer-links {
        display: none !important;
    }
"""
