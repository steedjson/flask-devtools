from flask import Flask, render_template_string

app = Flask(__name__)

# 前端 HTML 模板
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DevTools - 全球时间与转换</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <style>
        :root {
            --primary-color: #4f46e5;
            --accent-color: #818cf8;
            --bg-gradient: linear-gradient(135deg, #e0e7ff 0%, #f3e8ff 100%);
        }

        body {
            font-family: 'Inter', system-ui, -apple-system, sans-serif;
            background: var(--bg-gradient);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 40px 20px;
            color: #1f2937;
        }

        .main-container {
            max-width: 900px;
            width: 100%;
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-radius: 24px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.08);
            border: 1px solid rgba(255,255,255,0.6);
            overflow: hidden;
        }

        /* 头部区域 */
        .header-section {
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: white;
            padding: 40px 20px;
            text-align: center;
            position: relative;
        }
        
        /* 装饰背景圆 */
        .header-section::after {
            content: '';
            position: absolute;
            top: -50px;
            right: -50px;
            width: 200px;
            height: 200px;
            background: rgba(255,255,255,0.1);
            border-radius: 50%;
        }

        .local-time-wrapper {
            position: relative;
            z-index: 2;
        }

        .current-time-display {
            font-size: 4rem;
            font-weight: 700;
            line-height: 1;
            margin-bottom: 10px;
            text-shadow: 0 4px 10px rgba(0,0,0,0.2);
            font-variant-numeric: tabular-nums;
        }

        .current-date-display {
            font-size: 1.1rem;
            opacity: 0.9;
            font-weight: 300;
            margin-bottom: 20px;
        }

        .current-timestamp-badge {
            background: rgba(255,255,255,0.15);
            border: 1px solid rgba(255,255,255,0.2);
            padding: 8px 20px;
            border-radius: 50px;
            font-family: 'Courier New', monospace;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.3s;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        .current-timestamp-badge:hover {
            background: rgba(255,255,255,0.25);
            transform: translateY(-2px);
        }

        /* 世界时区网格 */
        .world-clock-section {
            padding: 20px 40px 0 40px;
            margin-bottom: 10px;
        }
        .world-clock-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
            gap: 15px;
        }
        .clock-card {
            background: rgba(255,255,255,0.5);
            border: 1px solid rgba(255,255,255,0.5);
            border-radius: 16px;
            padding: 15px;
            text-align: center;
            transition: all 0.3s ease;
        }
        .clock-card:hover {
            background: white;
            box-shadow: 0 10px 20px rgba(0,0,0,0.05);
            transform: translateY(-3px);
        }
        .clock-city {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: #6b7280;
            font-weight: 700;
            margin-bottom: 5px;
        }
        .clock-time {
            font-size: 1.4rem;
            font-weight: 600;
            color: #374151;
            font-variant-numeric: tabular-nums;
        }
        .clock-date-diff {
            font-size: 0.7rem;
            color: #9ca3af;
        }

        /* 工具区域 */
        .card-body {
            padding: 30px 40px 40px 40px;
        }

        .tool-section {
            background: #f9fafb;
            border-radius: 16px;
            border: 1px solid #e5e7eb;
            padding: 25px;
            margin-bottom: 25px;
            transition: 0.2s;
        }
        .tool-section:hover {
            border-color: #cbd5e1;
            background: #fff;
            box-shadow: 0 4px 15px rgba(0,0,0,0.03);
        }

        .section-header {
            display: flex;
            align-items: center;
            color: #4b5563;
            font-weight: 600;
            margin-bottom: 15px;
            font-size: 0.95rem;
        }
        .section-header i { margin-right: 10px; color: var(--primary-color); }

        .form-control {
            border-radius: 10px;
            padding: 12px;
            border: 1px solid #d1d5db;
            font-family: 'Courier New', monospace;
        }
        .form-control:focus {
            border-color: var(--primary-color);
            box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
        }

        .btn-convert {
            background: var(--primary-color);
            color: white;
            border-radius: 10px;
            padding: 12px;
            font-weight: 500;
            border: none;
            width: 100%;
            transition: 0.2s;
        }
        .btn-convert:hover {
            background: #4338ca;
            transform: translateY(-1px);
        }

        .input-group-text {
            background: white;
            border-left: none;
            border-radius: 0 10px 10px 0;
            cursor: pointer;
        }
        .input-group .form-control { border-right: none; }

        .footer {
            text-align: center;
            font-size: 0.8rem;
            color: #9ca3af;
            margin-top: 10px;
        }

        /* 移动端适配 */
        @media (max-width: 600px) {
            .current-time-display { font-size: 2.8rem; }
            .card-body, .world-clock-section { padding: 20px; }
            .world-clock-grid { grid-template-columns: 1fr 1fr; }
        }
    </style>
</head>
<body>

    <div class="main-container">
        <div class="header-section">
            <div class="local-time-wrapper">
                <div id="clock" class="current-time-display">00:00:00</div>
                <div id="date" class="current-date-display">...</div>
                
                <div class="current-timestamp-badge" onclick="copyText(this.innerText, '时间戳')" title="点击复制">
                    <i class="fas fa-stopwatch"></i>
                    <span id="now-timestamp">Loading...</span>
                </div>
            </div>
        </div>

        <div class="world-clock-section">
            <div class="world-clock-grid" id="world-clock-container">
                </div>
        </div>

        <div class="card-body">
            
            <div class="tool-section">
                <div class="section-header">
                    <i class="fas fa-code"></i> 时间戳转日期
                </div>
                <div class="row g-2 align-items-center">
                    <div class="col-md-5">
                        <input type="number" class="form-control" id="input-timestamp" placeholder="Unix 时间戳 (秒/毫秒)">
                    </div>
                    <div class="col-md-2">
                        <button class="btn-convert" onclick="convertTsToDate()">转换</button>
                    </div>
                    <div class="col-md-5">
                        <div class="input-group">
                            <input type="text" class="form-control" id="output-date" readonly placeholder="YYYY-MM-DD HH:MM:SS">
                            <span class="input-group-text" onclick="copyInput('output-date')">
                                <i class="far fa-copy text-secondary"></i>
                            </span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="tool-section mb-0">
                <div class="section-header">
                    <i class="far fa-calendar-check"></i> 日期转时间戳
                </div>
                <div class="row g-2 align-items-center">
                    <div class="col-md-5">
                        <input type="text" class="form-control" id="input-date" placeholder="YYYY-MM-DD HH:MM:SS">
                    </div>
                    <div class="col-md-2">
                        <button class="btn-convert" onclick="convertDateToTs()">转换</button>
                    </div>
                    <div class="col-md-5">
                        <div class="input-group">
                            <input type="text" class="form-control" id="output-timestamp" readonly placeholder="Unix Timestamp">
                            <span class="input-group-text" onclick="copyInput('output-timestamp')">
                                <i class="far fa-copy text-secondary"></i>
                            </span>
                        </div>
                    </div>
                </div>
                <div class="text-end mt-2">
                    <a href="#" class="text-decoration-none small text-secondary" onclick="fillCurrentTime(); return false;">
                        <i class="fas fa-magic me-1"></i>填入当前时间
                    </a>
                </div>
            </div>

            <div class="footer">Python 3.11 • Flask • DevTools</div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        // ================= 配置区域 =================
        // 你可以在这里自由添加想要显示的时区
        // IANA Time Zone Database names
        const timeZones = [
            { label: 'UTC', zone: 'UTC' },
            { label: '伦敦', zone: 'Europe/London' },
            { label: '纽约', zone: 'America/New_York' },
            { label: '东京', zone: 'Asia/Tokyo' },
            { label: '洛杉矶', zone: 'America/Los_Angeles' }
        ];

        // ================= 核心逻辑 =================

        function updateClocks() {
            const now = new Date();

            // 1. 更新主时钟 (本地时间)
            document.getElementById('clock').innerText = now.toLocaleTimeString('en-GB', { hour12: false });
            
            const dateOptions = { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' };
            document.getElementById('date').innerText = now.toLocaleDateString('zh-CN', dateOptions);
            
            // 更新时间戳 (秒)
            document.getElementById('now-timestamp').innerText = Math.floor(now.getTime() / 1000);

            // 2. 更新世界时区小卡片
            const container = document.getElementById('world-clock-container');
            
            // 如果是第一次运行，生成 HTML 结构
            if (container.children.length === 0) {
                let html = '';
                timeZones.forEach((tz, index) => {
                    html += `
                        <div class="clock-card">
                            <div class="clock-city">${tz.label}</div>
                            <div class="clock-time" id="tz-time-${index}">--:--</div>
                            <div class="clock-date-diff" id="tz-date-${index}">loading</div>
                        </div>
                    `;
                });
                container.innerHTML = html;
            }

            // 更新数据
            timeZones.forEach((tz, index) => {
                // 获取该时区的时间字符串
                const timeStr = now.toLocaleTimeString('en-GB', { 
                    timeZone: tz.zone, 
                    hour: '2-digit', 
                    minute: '2-digit' 
                });
                
                // 获取该时区的日期，用于判断是"今天"还是"昨天/明天"
                // 这里的逻辑稍微简化，直接显示日期
                const dateStr = now.toLocaleDateString('zh-CN', {
                    timeZone: tz.zone,
                    month: 'numeric',
                    day: 'numeric'
                });

                document.getElementById(`tz-time-${index}`).innerText = timeStr;
                document.getElementById(`tz-date-${index}`).innerText = dateStr;
            });
        }

        // 每秒刷新
        setInterval(updateClocks, 1000);
        updateClocks(); // 初始化

        // ================= 转换工具逻辑 =================

        function convertTsToDate() {
            let ts = document.getElementById('input-timestamp').value.trim();
            if (!ts) return;
            if (ts.length === 10) ts = ts * 1000;
            else ts = Number(ts);

            const date = new Date(ts);
            const output = isNaN(date.getTime()) ? "无效时间戳" : formatDate(date);
            document.getElementById('output-date').value = output;
        }

        function convertDateToTs() {
            const dateStr = document.getElementById('input-date').value.trim();
            if (!dateStr) return;
            const date = new Date(dateStr);
            const output = isNaN(date.getTime()) ? "无效日期" : Math.floor(date.getTime() / 1000);
            document.getElementById('output-timestamp').value = output;
        }

        function formatDate(date) {
            const pad = n => n < 10 ? '0' + n : n;
            return `${date.getFullYear()}-${pad(date.getMonth()+1)}-${pad(date.getDate())} ${pad(date.getHours())}:${pad(date.getMinutes())}:${pad(date.getSeconds())}`;
        }

        function fillCurrentTime() {
            document.getElementById('input-date').value = formatDate(new Date());
            convertDateToTs();
        }

        function copyInput(id) {
            const el = document.getElementById(id);
            el.select();
            navigator.clipboard.writeText(el.value);
            // 简单的视觉反馈
            const originalBorder = el.style.borderColor;
            el.style.borderColor = "#10b981";
            setTimeout(() => el.style.borderColor = originalBorder, 300);
        }
        
        function copyText(text, label) {
            // 只复制数字部分，去掉Loading或其他字符
            const cleanText = text.replace(/[^0-9]/g, ''); 
            navigator.clipboard.writeText(cleanText).then(() => {
                alert(`已复制当前${label}: ${cleanText}`);
            });
        }

        // 绑定回车事件
        document.getElementById('input-timestamp').addEventListener('keypress', (e) => e.key === 'Enter' && convertTsToDate());
        document.getElementById('input-date').addEventListener('keypress', (e) => e.key === 'Enter' && convertDateToTs());

    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
