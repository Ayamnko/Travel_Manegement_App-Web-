# -*- coding: utf-8 -*-
"""
カレンダーページのテンプレート
"""
from html import escape
import calendar
import json
from datetime import datetime, timedelta

def render_calendar(state):
    """
    カレンダー表示画面を生成
    
    Args:
        state: 状態辞書 (plans, year, month)
    """
    plans = state.get("plans", [])
    current_year = state.get("year", datetime.now().year)
    current_month = state.get("month", datetime.now().month)
    
    # 前月・次月の計算
    prev_month = current_month - 1
    prev_year = current_year
    if prev_month < 1:
        prev_month = 12
        prev_year -= 1
    
    next_month = current_month + 1
    next_year = current_year
    if next_month > 12:
        next_month = 1
        next_year += 1
    
    # カレンダーの生成（日曜日始まりに設定）
    calendar.setfirstweekday(calendar.SUNDAY)
    cal = calendar.monthcalendar(current_year, current_month)
    month_name = f"{current_year}年{current_month}月"
    
    # 色のバリエーション
    color_schemes = [
        {'gradient': 'linear-gradient(135deg, #42a5f5 0%, #1976d2 100%)', 'border': '#1565c0'},  # 青
        {'gradient': 'linear-gradient(135deg, #66bb6a 0%, #388e3c 100%)', 'border': '#2e7d32'},  # 緑
        {'gradient': 'linear-gradient(135deg, #ff7043 0%, #e64a19 100%)', 'border': '#d84315'},  # オレンジ
        {'gradient': 'linear-gradient(135deg, #ab47bc 0%, #7b1fa2 100%)', 'border': '#6a1b9a'},  # 紫
        {'gradient': 'linear-gradient(135deg, #26c6da 0%, #00acc1 100%)', 'border': '#0097a7'},  # シアン
        {'gradient': 'linear-gradient(135deg, #ec407a 0%, #c2185b 100%)', 'border': '#ad1457'},  # ピンク
        {'gradient': 'linear-gradient(135deg, #ffa726 0%, #f57c00 100%)', 'border': '#ef6c00'},  # 深オレンジ
        {'gradient': 'linear-gradient(135deg, #5c6bc0 0%, #3949ab 100%)', 'border': '#303f9f'},  # インディゴ
    ]
    
    # 日付ごとのプランをマッピング（位置情報付き）
    date_plans = {}
    plan_positions = {}  # プランごとの開始日、終了日、位置情報
    plan_colors = {}  # プランごとの色
    plan_indices = {}  # プランIDと元のインデックスのマッピング
    
    for idx, plan in enumerate(plans):
        start_date = plan.get('start_date', '')
        end_date = plan.get('end_date', '')
        
        if start_date:
            try:
                start = datetime.strptime(start_date, '%Y-%m-%d')
                end = datetime.strptime(end_date, '%Y-%m-%d') if end_date else start
                
                plan_id = f"plan_{idx}"
                # プランごとに色を割り当て
                plan_colors[plan_id] = color_schemes[idx % len(color_schemes)]
                plan_indices[plan_id] = idx  # 元のインデックスを保存
                
                plan_positions[plan_id] = {
                    'plan': plan,
                    'start': start,
                    'end': end,
                    'start_day': start.day if start.year == current_year and start.month == current_month else None,
                    'end_day': end.day if end.year == current_year and end.month == current_month else None
                }
                
                # 期間内の全日付にプランを追加
                current = start
                while current <= end:
                    if current.year == current_year and current.month == current_month:
                        day = current.day
                        if day not in date_plans:
                            date_plans[day] = []
                        date_plans[day].append({
                            'id': plan_id,
                            'plan': plan,
                            'index': idx,  # 元のインデックスを追加
                            'is_start': (current == start),
                            'is_end': (current == end),
                            'is_multi_day': (end - start).days > 0,
                            'color': plan_colors[plan_id]
                        })
                    current += timedelta(days=1)
            except ValueError:
                pass
    
    # カレンダーHTMLの生成
    calendar_html = ""
    for week in cal:
        calendar_html += "<tr>"
        for day in week:
            if day == 0:
                calendar_html += '<td class="empty-day"></td>'
            else:
                plans_for_day = date_plans.get(day, [])
                day_class = "calendar-day"
                
                # 今日の日付をハイライト
                today = datetime.now()
                if day == today.day and current_month == today.month and current_year == today.year:
                    day_class += " today"
                
                if plans_for_day:
                    day_class += " has-plans"
                    plans_html = ""
                    for plan_info in plans_for_day[:3]:  # 最大3件まで表示
                        plan = plan_info['plan']
                        plan_name = escape(plan.get('name', ''))
                        color = plan_info['color']
                        plan_index = plan_info['index']
                        
                        # 連続日の場合のクラスと表示内容
                        item_class = "plan-item"
                        display_text = plan_name
                        
                        if plan_info['is_multi_day']:
                            if plan_info['is_start']:
                                item_class += " plan-start"
                                display_text = f"🚀 {plan_name}"
                            elif plan_info['is_end']:
                                item_class += " plan-end"
                                display_text = f"{plan_name} 🏁"
                            else:
                                item_class += " plan-middle"
                                display_text = f"→ {plan_name} →"
                        
                        # インラインスタイルで色を適用
                        style = f"background: {color['gradient']}; border-left-color: {color['border']}; cursor: pointer;"
                        plans_html += f'<a href="/detail?index={plan_index}" class="{item_class}" style="{style}" title="{plan_name}">{display_text}</a>'
                    
                    if len(plans_for_day) > 3:
                        plans_html += f'<div class="plan-more" onclick="showMorePlans(event, {day})" data-day="{day}">他{len(plans_for_day) - 3}件 ▼</div>'
                    
                    calendar_html += f'<td class="{day_class}" data-day="{day}"><div class="day-number">{day}</div><div class="plans-list">{plans_html}</div></td>'
                else:
                    calendar_html += f'<td class="{day_class}"><div class="day-number">{day}</div></td>'
        calendar_html += "</tr>"
    
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>カレンダー - 旅行プラン管理システム</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Hiragino Kaku Gothic ProN", "Noto Sans JP", sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 10px;
            margin: 0;
            overflow-x: hidden;
        }}
        main {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 16px;
            padding: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-height: 98vh;
            overflow-y: auto;
        }}
        header {{
            text-align: center;
            margin-bottom: 16px;
            padding-bottom: 12px;
            border-bottom: 3px solid #f0f0f0;
        }}
        h1 {{
            font-size: 26px;
            font-weight: 700;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 4px;
        }}
        .subtitle {{
            color: #666;
            font-size: 12px;
        }}
        .calendar-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
            padding: 12px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 12px;
        }}
        .calendar-header h2 {{
            font-size: 20px;
            color: #333;
        }}
        .nav-buttons {{
            display: flex;
            gap: 12px;
        }}
        .nav-btn {{
            padding: 10px 20px;
            background: white;
            border: 2px solid #667eea;
            border-radius: 8px;
            color: #667eea;
            text-decoration: none;
            font-weight: 600;
            transition: all 0.3s;
        }}
        .nav-btn:hover {{
            background: #667eea;
            color: white;
            transform: translateY(-2px);
        }}
        .back-btn {{
            padding: 8px 16px;
            background: #6c757d;
            border: none;
            border-radius: 8px;
            color: white;
            text-decoration: none;
            font-weight: 600;
            transition: all 0.3s;
            display: inline-block;
            margin-bottom: 12px;
            font-size: 14px;
        }}
        .back-btn:hover {{
            background: #5a6268;
            transform: translateY(-2px);
        }}
        .calendar-table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0,0,0,0.07);
            table-layout: fixed;
        }}
        .calendar-table th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 16px;
            text-align: center;
            font-weight: 600;
            font-size: 14px;
            width: 14.28%;
        }}
        .calendar-table td {{
            border: 1px solid #e0e0e0;
            padding: 6px;
            vertical-align: top;
            height: 90px;
            position: relative;
            width: 14.28%;
        }}
        .empty-day {{
            background: #f8f9fa;
        }}
        .calendar-day {{
            background: white;
            transition: all 0.2s;
        }}
        .calendar-day:hover {{
            background: #f8f9ff;
        }}
        .calendar-day.today {{
            background: linear-gradient(135deg, #fff9e6 0%, #ffe6cc 100%);
            border: 2px solid #ff9800;
        }}
        .calendar-day.has-plans {{
            background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
        }}
        .day-number {{
            font-size: 16px;
            font-weight: 700;
            color: #333;
            margin-bottom: 4px;
        }}
        .plans-list {{
            font-size: 11px;
        }}
        .plan-item {{
            background: linear-gradient(135deg, #42a5f5 0%, #1976d2 100%);
            color: white;
            padding: 4px 8px;
            border-radius: 5px;
            margin-bottom: 3px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            font-weight: 600;
            box-shadow: 0 2px 4px rgba(0,0,0,0.15);
            border-left: 3px solid #1565c0;
            text-decoration: none;
            display: block;
            transition: opacity 0.2s, transform 0.2s;
        }}
        .plan-item:hover {{
            opacity: 0.85;
            transform: translateX(2px);
        }}
        .plan-start {{
            border-radius: 8px 4px 4px 8px;
            border-right: 3px solid rgba(255,255,255,0.4);
            position: relative;
            border-left: 4px solid;
            padding-left: 8px;
            font-weight: 700;
        }}
        .plan-start::after {{
            content: '';
            position: absolute;
            right: -3px;
            top: 50%;
            transform: translateY(-50%);
            width: 0;
            height: 0;
            border-top: 6px solid transparent;
            border-bottom: 6px solid transparent;
            border-left: 6px solid rgba(255,255,255,0.6);
        }}
        .plan-middle {{
            border-radius: 0;
            border-left: 2px dashed rgba(255,255,255,0.6);
            border-right: 2px dashed rgba(255,255,255,0.6);
            margin-left: -1px;
            position: relative;
            text-align: center;
            font-style: italic;
            opacity: 0.95;
        }}
        .plan-end {{
            border-radius: 4px 8px 8px 4px;
            border-left: 3px solid rgba(255,255,255,0.4);
            border-right: 4px solid;
            margin-left: -1px;
            padding-right: 8px;
            font-weight: 700;
            text-align: right;
        }}
        .plan-end::before {{
            content: '';
            position: absolute;
            left: -3px;
            top: 50%;
            transform: translateY(-50%);
            width: 0;
            height: 0;
            border-top: 6px solid transparent;
            border-bottom: 6px solid transparent;
            border-right: 6px solid rgba(255,255,255,0.6);
        }}
        .plan-more {{
            color: #1976d2;
            font-style: italic;
            padding: 4px 10px;
            font-weight: 600;
            font-size: 11px;
            cursor: pointer;
            background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
            border-radius: 4px;
            text-align: center;
            transition: all 0.2s;
            user-select: none;
        }}
        .plan-more:hover {{
            background: linear-gradient(135deg, #bbdefb 0%, #90caf9 100%);
            transform: translateY(-1px);
            box-shadow: 0 2px 4px rgba(0,0,0,0.15);
        }}
        .context-menu {{
            position: fixed;
            background: white;
            border-radius: 8px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.2);
            padding: 8px;
            z-index: 1000;
            min-width: 220px;
            max-width: 320px;
            max-height: 400px;
            overflow-y: auto;
            display: none;
            border: 2px solid #e0e0e0;
        }}
        .context-menu.show {{
            display: block;
            animation: fadeIn 0.15s ease-out;
        }}
        @keyframes fadeIn {{
            from {{
                opacity: 0;
                transform: translateY(-10px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        .context-menu-header {{
            font-weight: 700;
            color: #333;
            padding: 8px 12px;
            border-bottom: 2px solid #f0f0f0;
            margin-bottom: 6px;
            font-size: 13px;
        }}
        .context-menu-item {{
            padding: 6px 12px;
            margin: 2px 0;
            border-radius: 5px;
            cursor: pointer;
            transition: all 0.2s;
            font-size: 11px;
            color: white;
            text-decoration: none;
            display: block;
            font-weight: 600;
            box-shadow: 0 2px 4px rgba(0,0,0,0.15);
        }}
        .context-menu-item:hover {{
            opacity: 0.85;
            transform: translateX(4px);
        }}
        footer {{
            margin-top: 16px;
            padding-top: 12px;
            border-top: 2px solid #f0f0f0;
            text-align: center;
            color: #888;
            font-size: 0.85em;
        }}
        @media (max-width: 768px) {{
            main {{
                padding: 20px;
            }}
            h1 {{
                font-size: 24px;
            }}
            .calendar-table td {{
                height: 80px;
                padding: 4px;
            }}
            .day-number {{
                font-size: 14px;
            }}
            .plan-item {{
                font-size: 10px;
                padding: 2px 4px;
            }}
        }}
    </style>
</head>
<body>
    <main>
        <header>
            <h1>📅 旅行カレンダー</h1>
            <div class="subtitle">月別の旅行プランを確認できます</div>
        </header>
        
        <a href="/" class="back-btn">📋 一覧に戻る</a>
        
        <div class="calendar-header">
            <div class="nav-buttons">
                <a href="/calendar?year={prev_year}&month={prev_month}" class="nav-btn">← 前月</a>
            </div>
            <h2>{month_name}</h2>
            <div class="nav-buttons">
                <a href="/calendar?year={next_year}&month={next_month}" class="nav-btn">次月 →</a>
            </div>
        </div>
        
        <table class="calendar-table">
            <thead>
                <tr>
                    <th>日</th>
                    <th>月</th>
                    <th>火</th>
                    <th>水</th>
                    <th>木</th>
                    <th>金</th>
                    <th>土</th>
                </tr>
            </thead>
            <tbody>
                {calendar_html}
            </tbody>
        </table>
        
        <footer>© 2025 旅行プラン管理システム - あなたの旅を記録し、思い出を残す</footer>
        
        <div id="contextMenu" class="context-menu"></div>
    </main>
    
    <script>
        // スクロール位置を保存
        function saveScrollPosition() {{
            sessionStorage.setItem('calendarScrollPosition', window.scrollY);
        }}
        
        // スクロール位置を復元
        window.addEventListener('DOMContentLoaded', function() {{
            const scrollPos = sessionStorage.getItem('calendarScrollPosition');
            if (scrollPos) {{
                window.scrollTo(0, parseInt(scrollPos));
                sessionStorage.removeItem('calendarScrollPosition');
            }}
        }});
        
        // ナビゲーションリンクにスクロール保存を追加
        document.querySelectorAll('.nav-btn').forEach(function(link) {{
            link.addEventListener('click', saveScrollPosition);
        }});
        
        // コンテキストメニュー機能
        const plansDataRaw = {json.dumps(date_plans)};
        
        function showMorePlans(event, day) {{
            event.preventDefault();
            event.stopPropagation();
            
            const menu = document.getElementById('contextMenu');
            const allPlans = plansDataRaw[day] || [];
            
            // 既に表示されている最初の3件を除外
            const hiddenPlans = allPlans.slice(3);
            
            if (hiddenPlans.length === 0) return;
            
            // メニュー内容を生成（非表示の予定のみ）
            let menuHTML = `<div class="context-menu-header">${{day}}日の予定 (残り${{hiddenPlans.length}}件)</div>`;
            
            hiddenPlans.forEach(planInfo => {{
                const plan = planInfo.plan;
                const color = planInfo.color;
                const index = planInfo.index;
                let displayText = plan.name;
                
                if (planInfo.is_multi_day) {{
                    if (planInfo.is_start) {{
                        displayText = '🚀 ' + plan.name;
                    }} else if (planInfo.is_end) {{
                        displayText = plan.name + ' 🏁';
                    }} else {{
                        displayText = '→ ' + plan.name + ' →';
                    }}
                }}
                
                const style = `background: ${{color.gradient}}; border-left: 3px solid ${{color.border}};`;
                menuHTML += `<a href="/detail?index=${{index}}" class="context-menu-item" style="${{style}}" title="${{plan.name}}">${{displayText}}</a>`;
            }});
            
            menu.innerHTML = menuHTML;
            
            // 位置を調整（クリックした要素の右側に表示）
            const rect = event.target.getBoundingClientRect();
            
            // メニューのサイズ
            const menuWidth = 280;
            const menuMaxHeight = 400;
            const margin = 10;
            
            // セルの位置を取得（「他N件」の親要素のtd）
            const cell = event.target.closest('td');
            const cellRect = cell ? cell.getBoundingClientRect() : rect;
            
            // 画面上の絶対位置を使用（fixed positionなのでスクロールと連動）
            let left = cellRect.right + margin;  // セルの右端から表示
            let top = rect.top;
            
            // 右側に表示できない場合は左側に表示
            if (left + menuWidth > window.innerWidth - margin) {{
                left = cellRect.left - menuWidth + margin + 50;  // メニューの右端がセルの左端に揃う
                
                // 左側にも表示できない場合は画面内に収める
                if (left < margin) {{
                    left = margin;
                }}
            }}
            
            // 上下の位置調整
            if (top + menuMaxHeight > window.innerHeight - margin) {{
                // 下に収まらない場合は画面の一番下に配置
                top = Math.max(margin, window.innerHeight - menuMaxHeight - margin);
            }}
            if (top < margin) {{
                top = margin;
            }}
            
            menu.style.left = left + 'px';
            menu.style.top = top + 'px';
            menu.classList.add('show');
        }}
        
        // クリック外しでメニューを閉じる
        document.addEventListener('click', function(event) {{
            const menu = document.getElementById('contextMenu');
            if (!event.target.closest('.plan-more') && !event.target.closest('.context-menu')) {{
                menu.classList.remove('show');
            }}
        }});
        
        // ESCキーでメニューを閉じる
        document.addEventListener('keydown', function(event) {{
            if (event.key === 'Escape') {{
                document.getElementById('contextMenu').classList.remove('show');
            }}
        }});
        
        // スクロール時にメニューを閉じる
        document.querySelector('main').addEventListener('scroll', function() {{
            document.getElementById('contextMenu').classList.remove('show');
        }});
    </script>
</body>
</html>"""
