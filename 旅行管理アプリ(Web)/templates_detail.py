# -*- coding: utf-8 -*-
"""
詳細ページのテンプレート
"""
from html import escape

def generate_html(plan, index):
    """
    プランの詳細ページを生成
    
    Args:
        plan: プランデータの辞書
        index: プランのインデックス番号
    """
    return f"""<!doctype html>
<html lang="ja">
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>プラン詳細 - {escape(plan.get('name', ''))}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{ 
            font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic UI", "Meiryo", sans-serif; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 24px;
        }}
        main {{ 
            max-width: 800px; 
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        }}
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 32px 40px;
            border-radius: 16px 16px 0 0;
            margin: -40px -40px 32px -40px;
            text-align: center;
        }}
        header h1 {{ 
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }}
        section {{ 
            padding: 0;
        }}
        h2 {{
            font-size: 24px;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 12px;
            border-bottom: 3px solid #667eea;
        }}
        .detail-table {{ 
            width: 100%; 
            border-collapse: collapse;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            margin-bottom: 24px;
        }}
        .detail-table th, .detail-table td {{ 
            padding: 16px 20px; 
            text-align: left; 
        }}
        .detail-table th {{ 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-weight: 600;
            width: 150px;
            border: none;
        }}
        .detail-table td {{
            background: white;
            color: #555;
            border-bottom: 1px solid #f0f0f0;
        }}
        .detail-table tr:last-child td {{
            border-bottom: none;
        }}
        .button-group {{
            display: flex;
            gap: 12px;
            margin-top: 24px;
            flex-wrap: wrap;
            justify-content: center;
        }}
        .back-button {{ 
            display: inline-block; 
            padding: 12px 24px; 
            background: #6c757d;
            color: white; 
            text-decoration: none; 
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
            border: none;
            cursor: pointer;
            font-size: 14px;
        }}
        .back-button:hover {{
            background: #5a6268;
            transform: translateY(-2px);
        }}
        .edit-button {{ 
            display: inline-block; 
            padding: 12px 24px; 
            background: linear-gradient(135deg, #FF9800 0%, #F57C00 100%);
            color: white; 
            text-decoration: none; 
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
            border: none;
            cursor: pointer;
            font-size: 14px;
        }}
        .edit-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(255, 152, 0, 0.4);
        }}
        .delete-button {{ 
            display: inline-block; 
            padding: 12px 24px; 
            background: linear-gradient(135deg, #f44336 0%, #d32f2f 100%);
            color: white; 
            text-decoration: none; 
            border-radius: 8px;
            border: none;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.3s ease;
        }}
        .delete-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(244, 67, 54, 0.4);
        }}
        footer {{ 
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid #f0f0f0;
            text-align: center;
            color: #888;
            font-size: 0.9em;
        }}
        @media (max-width: 768px) {{
            main {{
                padding: 20px;
            }}
            header h1 {{
                font-size: 1.8em;
            }}
            h2 {{
                font-size: 1.5em;
            }}
            .button-group {{
                flex-direction: column;
            }}
            .back-button, .edit-button, .delete-button {{
                width: 100%;
            }}
            .detail-table th {{
                width: 120px;
            }}
        }}
    </style>
    <body>
        <main>
            <header>
                <h1>旅行プラン管理システム</h1>
            </header>
            <section>
                <h2>{escape(plan.get('name', ''))}</h2>
                <table class="detail-table">
                    <tr>
                        <th>プラン名</th>
                        <td>{escape(plan.get('name', ''))}</td>
                    </tr>
                    <tr>
                        <th>開始日</th>
                        <td>{escape(plan.get('start_date', ''))}</td>
                    </tr>
                    <tr>
                        <th>終了日</th>
                        <td>{escape(plan.get('end_date', ''))}</td>
                    </tr>
                    <tr>
                        <th>場所</th>
                        <td>{escape(plan.get('location', ''))}</td>
                    </tr>
                    <tr>
                        <th>予算</th>
                        <td>{escape(str(plan.get('budget', '')) + '円')}</td>
                    </tr>
                    <tr>
                        <th>説明</th>
                        <td style="white-space: pre-wrap;">{escape(plan.get('desc', ''))}</td>
                    </tr>
                </table>
                <div class="button-group">
                    <a href="/" class="back-button">📋 一覧に戻る</a>
                    <a href="/edit?index={index}" class="edit-button">✏️ 編集</a>
                    <form method="POST" action="/delete?index={index}" style="display: inline;" onsubmit="return confirm('本当に削除しますか？');">
                        <button type="submit" class="delete-button">🗑️ 削除</button>
                    </form>
                </div>
            </section>
            <footer>© 2025 旅行プラン管理システム - あなたの旅を記録し、思い出を残す</footer>
        </main>
    </body>
</html>"""
