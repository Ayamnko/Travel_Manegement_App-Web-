# -*- coding: utf-8 -*-
"""
編集ページのテンプレート
"""
from html import escape

def generate_html(plan, index, errors=None, form_data=None):
    """
    プランの編集ページを生成
    
    Args:
        plan: 元のプランデータの辞書
        index: プランのインデックス番号
        errors: エラーメッセージの辞書
        form_data: フォーム入力データ（エラー時の再表示用）
    """
    errors = errors or {}
    # フォームデータがあればそれを使用、なければ元のプランデータを使用
    form_data = form_data if form_data else plan
    
    # エラーメッセージの表示
    error_html = ""
    if errors:
        error_list = "".join(f"<li>{escape(msg)}</li>" for msg in errors.values())
        error_html = f'<div class="error-box"><ul>{error_list}</ul></div>'
    
    return f"""<!doctype html>
<html lang="ja">
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>プラン編集 - {escape(plan.get('name', ''))}</title>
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
            padding: 40px 20px;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .container {{
            width: 100%;
            max-width: 650px;
            background: white;
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }}
        h1 {{
            font-size: 28px;
            font-weight: 700;
            color: #333;
            margin-bottom: 8px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        .subtitle {{
            color: #666;
            margin-bottom: 32px;
            font-size: 14px;
        }}
        .form-group {{
            margin-bottom: 24px;
        }}
        label {{
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
            font-size: 14px;
        }}
        input[type="text"],
        input[type="date"],
        input[type="number"],
        textarea {{
            width: 100%;
            padding: 12px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 15px;
            transition: all 0.3s;
            font-family: inherit;
        }}
        input:focus,
        textarea:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}
        textarea {{
            resize: vertical;
            min-height: 120px;
        }}
        .error-box {{
            background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%);
            border-left: 4px solid #eb3349;
            padding: 16px 20px;
            margin-bottom: 24px;
            border-radius: 8px;
            color: #c62828;
        }}
        .error-box ul {{
            margin: 0;
            padding-left: 20px;
            list-style: none;
        }}
        .error-box li::before {{
            content: "⚠️ ";
            margin-right: 8px;
        }}
        .button-group {{
            display: flex;
            gap: 12px;
            margin-top: 32px;
        }}
        button {{
            padding: 14px 28px;
            border: none;
            border-radius: 8px;
            font-size: 15px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s;
            font-family: inherit;
        }}
        .btn-submit {{
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            flex: 1;
        }}
        .btn-submit:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 24px rgba(245, 87, 108, 0.4);
        }}
        .btn-cancel {{
            background: #6c757d;
            color: white;
            min-width: 120px;
            padding: 14px 28px;
            border: none;
            border-radius: 8px;
            font-size: 15px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s;
            font-family: inherit;
        }}
        .btn-cancel:hover {{
            background: #5a6268;
            transform: translateY(-2px);
        }}
        .required {{
            color: #eb3349;
            margin-left: 4px;
        }}
        .field-error {{
            color: #eb3349;
            font-size: 13px;
            margin-top: 6px;
            font-weight: 500;
        }}
        @media (max-width: 768px) {{
            .container {{
                padding: 28px 20px;
            }}
            h1 {{
                font-size: 24px;
            }}
        }}
    </style>
    <body>
        <div class="container">
            <h1>📝 プランを編集</h1>
            <div class="subtitle">旅行プランの内容を更新できます</div>
            {error_html}
            <form method="POST" action="/edit?index={index}">
                <div class="form-group">
                    <label for="name">プラン名<span class="required">*</span></label>
                    <input type="text" id="name" name="name" value="{escape(form_data.get('name', ''))}" required>
                    {'<div class="field-error">' + escape(errors.get('name', '')) + '</div>' if errors.get('name') else ''}
                </div>
                
                <div class="form-group">
                    <label for="start_date">開始日<span class="required">*</span></label>
                    <input type="date" id="start_date" name="start_date" value="{escape(form_data.get('start_date', ''))}" required>
                    {'<div class="field-error">' + escape(errors.get('start_date', '')) + '</div>' if errors.get('start_date') else ''}
                </div>
                
                <div class="form-group">
                    <label for="end_date">終了日<span class="required">*</span></label>
                    <input type="date" id="end_date" name="end_date" value="{escape(form_data.get('end_date', ''))}" required>
                    {'<div class="field-error">' + escape(errors.get('end_date', '')) + '</div>' if errors.get('end_date') else ''}
                </div>
                
                <div class="form-group">
                    <label for="location">場所<span class="required">*</span></label>
                    <input type="text" id="location" name="location" value="{escape(form_data.get('location', ''))}" required>
                    {'<div class="field-error">' + escape(errors.get('location', '')) + '</div>' if errors.get('location') else ''}
                </div>
                
                <div class="form-group">
                    <label for="budget">予算 (円)</label>
                    <input type="number" id="budget" name="budget" value="{escape(str(form_data.get('budget', '')))}" min="0">
                </div>
                
                <div class="form-group">
                    <label for="desc">説明</label>
                    <textarea id="desc" name="desc">{escape(form_data.get('desc', ''))}</textarea>
                </div>
                
                <div class="button-group">
                    <button type="submit" class="btn-submit">更新する</button>
                    <a href="/detail?index={index}" class="btn-cancel" style="display: inline-flex; align-items: center; justify-content: center; text-decoration: none;">キャンセル</a>
                </div>
            </form>
        </div>
    </body>
</html>"""
