# -*- coding: utf-8 -*-
"""
削除済みプランの詳細ページのテンプレート
"""
from html import escape

def generate_html(plan, index):
    """
    削除済みプランの詳細ページを生成
    
    Args:
        plan: プランデータの辞書
        index: プランのインデックス番号
    """
    return f"""<!doctype html>
<html lang="ja">
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>削除済みプラン詳細 - {escape(plan.get('name', ''))}</title>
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
        .deleted-notice {{
            background: linear-gradient(135deg, #fff3e0 0%, #ffe0b2 100%);
            border: 2px solid #ff9800;
            padding: 16px 20px;
            margin-bottom: 24px;
            border-radius: 12px;
            color: #e65100;
            font-weight: 600;
            text-align: center;
            box-shadow: 0 4px 12px rgba(255, 152, 0, 0.2);
        }}
        .detail-table {{ 
            width: 100%; 
            border-collapse: collapse;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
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
        .restore-button {{ 
            padding: 12px 24px; 
            background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
            color: white; 
            text-decoration: none; 
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.3s ease;
        }}
        .restore-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(76, 175, 80, 0.4);
        }}
        .delete-button {{ 
            padding: 12px 24px; 
            background: linear-gradient(135deg, #f44336 0%, #d32f2f 100%);
            color: white; 
            text-decoration: none; 
            border: none;
            border-radius: 8px;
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
            .back-button, .restore-button, .delete-button {{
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
                <div class="deleted-notice">
                    ⚠️ このプランは削除済みです。復元または完全削除を選択できます。
                </div>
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
                    <tr>
                        <th>削除日時</th>
                        <td>{escape(plan.get('deleted_at', ''))}</td>
                    </tr>
                </table>
                <div class="button-group">
                    <a href="/deleted" class="back-button">削除済み一覧に戻る</a>
                    <form method="POST" action="/restore-single?index={index}" style="display: inline;">
                        <button type="submit" class="restore-button">このプランを復活</button>
                    </form>
                    <form method="POST" action="/permanent-delete-single?index={index}" style="display: inline;" onsubmit="return confirm('このプランを完全に削除しますか？\\n\\nこの操作は取り消せません。');">
                        <button type="submit" class="delete-button">完全削除</button>
                    </form>
                </div>
            </section>
            <footer>© 2025 旅行プラン管理システム - あなたの旅を記録し、思い出を残す</footer>
        </main>
    </body>
</html>"""
