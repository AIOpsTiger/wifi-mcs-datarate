import gradio as gr
from config import protocol_params, modulation_coding, subcarrier_counts, bits_per_symbol_map, main_css

def parse_coding_rate(coding_rate):
    """解析编码率字符串为数值"""
    cr_parts = coding_rate.split('/')
    return int(cr_parts[0]) / int(cr_parts[1])

def get_effective_symbol_duration(protocol):
    """获取协议的有效符号间隔"""
    return 12.8 if protocol in ['11ax', '11be'] else 3.2

def calculate_data_rate(protocol, mcs, spatial_streams, bandwidth, gi):
    """
    计算单个MCS配置的数据率
    计算逻辑：
    数据速率 = 子载波数 * 调制阶数 * 编码率 * 空间流数 / (符号持续时间 + 保护间隔持续时间)
    """
    # 获取调制方案信息
    mod_info = modulation_coding[mcs]
    modulation = mod_info['modulation']
    coding_rate = mod_info['coding_rate']
    
    # 获取每符号比特数和编码率
    bits_per_symbol = bits_per_symbol_map[modulation]
    coding_rate_value = parse_coding_rate(coding_rate)
    
    # 提取空间流数量
    ss = int(spatial_streams.split('x')[0])
    
    # 提取频宽数值(MHz)
    bw = int(bandwidth.replace('MHz', ''))
    
    # 获取子载波数量
    subcarriers = subcarrier_counts[protocol].get(bw, 0)
    if subcarriers == 0:
        return None
    
    # 计算符号持续时间
    symbol_duration = get_effective_symbol_duration(protocol) + gi
    
    # 计算数据率 (Mbps)
    data_rate = (bits_per_symbol * coding_rate_value * subcarriers * ss) / symbol_duration
    return round(data_rate, 1)

def generate_html_table(results, protocol, spatial_streams, bandwidth, gi_options):
    """生成HTML表格"""
    html = "<h3>WiFi MCS速率计算结果(单位: Mbps)</h3>"
    html += f"<p>协议: {protocol}, 空间流: {spatial_streams}, 频宽: {bandwidth}</p>"
    html += "<table border='1'><tr>"
    
    # 表头
    headers = ['MCS', 'Modulation', 'Coding Rate'] + [f'GI={gi}us' for gi in gi_options]
    for header in headers:
        html += f"<th>{header}</th>"
    html += "</tr>"
    
    # 表格内容
    for row in results:
        html += "<tr>"
        for header in headers:
            html += f"<td>{row.get(header, '')}</td>"
        html += "</tr>"
    html += "</table>"
    
    return html

def calculate_mcs_rate(protocol, spatial_streams, bandwidth):
    """计算WiFi MCS速率
    
    参数:
    protocol: WiFi协议 (11a, 11g, 11n, 11ac, 11ax, 11be)
    spatial_streams: 空间流数量 (1x1, 2x2, 3x3, 4x4, 8x8, 16x16)
    bandwidth: 频宽 (20MHz, 40MHz, 80MHz, 160MHz, 320MHz)
    
    返回:
    计算结果: 包含MCS 0-13的速率表格HTML
    """
    # 提取空间流数量
    ss = int(spatial_streams.split('x')[0])
    
    # 提取频宽数值(MHz)
    bw = int(bandwidth.replace('MHz', ''))
    
    # 检查参数有效性
    params = protocol_params[protocol]
    if ss > params['max_nss']:
        return f"错误: {protocol}协议最大支持{params['max_nss']}空间流"
    
    if bw > params['max_bw']:
        return f"错误: {protocol}协议最大支持{params['max_bw']}MHz频宽"
    
    # 检查子载波数量是否有效
    if bw not in subcarrier_counts[protocol]:
        return f"错误: {protocol}协议不支持{bandwidth}频宽"
    
    # 计算数据速率
    results = []
    max_mcs = params['max_mcs']

    for mcs in range(max_mcs + 1):
        if mcs > 13:  # 11be协议最高支持到MCS 13, 11bn 23
            break
            
        # 获取调制方案信息
        mod_info = modulation_coding[mcs]
        modulation = mod_info['modulation']
        coding_rate = mod_info['coding_rate']
        
        # 计算不同保护间隔下的数据率
        gi_rates = {}
        for gi in params['gi_options']:
            data_rate = calculate_data_rate(protocol, mcs, spatial_streams, bandwidth, gi)
            gi_rates[f'GI={gi}us'] = data_rate
        
        # 根据协议计算显示的MCS
        display_mcs = mcs
        if protocol == '11n':
            display_mcs += (ss - 1) * 8

        results.append({
            'MCS': display_mcs,
            'Modulation': modulation,
            'Coding Rate': coding_rate,
            **gi_rates
        })
    
    # 生成HTML表格
    return generate_html_table(results, protocol, spatial_streams, bandwidth, params['gi_options'])

# 根据协议更新空间流和频宽选项
def update_options(protocol):
    """根据选择的协议更新空间流和频宽选项"""
    # 获取协议参数
    params = protocol_params[protocol]
    max_nss = params['max_nss']
    max_bw = params['max_bw']
    
    # 可用的空间流和频宽选项
    available_ss = [1, 2, 3, 4, 8, 16]
    available_bw = [20, 40, 80, 160, 320]
    
    # 根据最大空间流生成选项
    spatial_streams_options = [f"{i}x{i}" for i in available_ss if i <= max_nss]
    
    # 根据最大频宽生成选项
    bandwidth_options = [f"{bw}MHz" for bw in available_bw if bw <= max_bw]
    
    # 设置默认值 - 优先选择常用配置
    default_ss = "2x2" if "2x2" in spatial_streams_options else spatial_streams_options[0]
    default_bw = "80MHz" if "80MHz" in bandwidth_options else bandwidth_options[-1]
    
    return gr.update(choices=spatial_streams_options, value=default_ss), gr.update(choices=bandwidth_options, value=default_bw)

# 创建Gradio界面
with gr.Blocks(title="WiFi MCS速率计算器", theme=gr.themes.Soft(), css=main_css) as demo:
    with gr.Row():
        with gr.Column(scale=1, min_width=720):
            gr.Markdown("# WiFi MCS速率计算器")
            gr.Markdown("计算不同WiFi协议、空间流和频宽下的MCS速率")
            
            protocol = gr.Radio(["11a", "11g", "11n", "11ac", "11ax", "11be"], label="WiFi协议", value="11ax")
            spatial_streams = gr.Radio([], label="空间流")
            bandwidth = gr.Radio([], label="频宽")
            calculate_button = gr.Button("计算MCS速率", variant="primary")
        
        with gr.Column(scale=2):
            result = gr.HTML()
    
    # 当协议选择改变时，更新空间流和频宽选项
    protocol.change(fn=update_options, inputs=protocol, outputs=[spatial_streams, bandwidth])
    
    # 点击计算按钮时，调用计算函数
    calculate_button.click(fn=calculate_mcs_rate, inputs=[protocol, spatial_streams, bandwidth], outputs=result)
    
    # 页面加载时，根据默认协议更新选项
    demo.load(fn=lambda: update_options("11ax"), inputs=None, outputs=[spatial_streams, bandwidth])

# 启动应用
demo.launch(
    server_name="0.0.0.0",
    server_port=8090,
    show_api=False,
    show_error=True,
    share=False, # 设置成True, 会生成一个公网链接。
)
