# -*- coding: utf-8 -*-
"""
標準ライブラリのみでのシンプルテンプレート。
配布時点ではトップ画面とエラーページ程度。課題で拡張していく。
"""
from html import escape

def _base(title, body_html):
    return f"""<!doctype html>
<html lang="ja">
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{escape(title)}</title>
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
            padding: 20px;
        }}
        main {{ 
            max-width: 1200px; 
            margin: 0 auto;
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        header {{ 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 32px 40px;
            border-bottom: 4px solid rgba(255,255,255,0.1);
        }}
        header h1 {{ 
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 8px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }}
        header div {{
            opacity: 0.95;
            font-size: 14px;
        }}
        section {{ 
            padding: 32px 40px;
        }}
        section h2 {{
            font-size: 24px;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 12px;
            border-bottom: 3px solid #667eea;
        }}
        .search-bar {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 24px;
            border: 1px solid #e0e0e0;
        }}
        .search-bar input[type="text"] {{
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 15px;
            transition: all 0.3s;
        }}
        .search-bar input[type="text"]:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}
        .sort-select {{
            padding: 8px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            background: white;
            color: #333;
            cursor: pointer;
            transition: all 0.3s;
            min-width: 160px;
            height: 40px;
        }}
        .sort-select:hover {{
            border-color: #667eea;
            background: #f8f9fa;
        }}
        .sort-select:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}
        .action-buttons {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
        }}
        .btn {{
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }}
        .btn-primary {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}
        .btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }}
        .btn-success {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
        }}
        .btn-success:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(56, 239, 125, 0.4);
        }}
        .btn-danger {{
            background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
            color: white;
        }}
        .btn-danger:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(235, 51, 73, 0.4);
        }}
        .btn-secondary {{
            background: #6c757d;
            color: white;
        }}
        .btn-secondary:hover {{
            background: #5a6268;
            transform: translateY(-2px);
        }}
        .btn-calendar {{
            background: linear-gradient(135deg, #00bcd4 0%, #0097a7 100%);
            color: white;
        }}
        .btn-calendar:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 188, 212, 0.4);
        }}
        .btn-export {{
            background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%);
            color: white;
        }}
        .btn-calendar:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 188, 212, 0.4);
        }}
        .btn-export {{
            background: linear-gradient(135deg, #9c27b0 0%, #7b1fa2 100%);
            color: white;
        }}
        .btn-export:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(156, 39, 176, 0.4);
        }}
        button:disabled {{
            background: #ccc !important;
            cursor: not-allowed;
            transform: none !important;
        }}
        .sort-btn-asc {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%) !important;
            color: white !important;
            border: 2px solid #11998e !important;
        }}
        .sort-btn-asc:hover {{
            transform: translateY(-2px) !important;
            box-shadow: 0 4px 12px rgba(56, 239, 125, 0.4) !important;
        }}
        .sort-btn-desc {{
            background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%) !important;
            color: white !important;
            border: 2px solid #eb3349 !important;
        }}
        .sort-btn-desc:hover {{
            transform: translateY(-2px) !important;
            box-shadow: 0 4px 12px rgba(235, 51, 73, 0.4) !important;
        }}
        table {{ 
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        }}
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 16px 12px;
            text-align: left;
            font-weight: 600;
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        td {{ 
            padding: 16px 12px;
            border-bottom: 1px solid #f0f0f0;
            vertical-align: middle;
        }}
        tr:last-child td {{
            border-bottom: none;
        }}
        tr:hover {{
            background-color: #f8f9fa;
        }}
        .detail-btn-cell {{
            border: none !important;
            padding: 16px 12px !important;
        }}
        .detail-btn-cell a {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 8px 16px;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 600;
            font-size: 13px;
            transition: all 0.3s;
            display: inline-block;
        }}
        .detail-btn-cell a:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }}
        .empty {{ 
            color: #999;
            text-align: center;
            padding: 60px 20px;
            font-size: 16px;
        }}
        .msg {{ 
            background: linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%);
            border-left: 4px solid #38ef7d;
            padding: 16px 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            font-weight: 500;
        }}
        .error {{ 
            color: #eb3349;
            font-weight: 600;
        }}
        .pagination {{
            margin-top: 32px;
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
        }}
        .page-btn, .page-num {{
            padding: 10px 16px;
            border: 2px solid #e0e0e0;
            text-decoration: none;
            color: #333;
            border-radius: 8px;
            background: white;
            font-weight: 600;
            transition: all 0.3s;
            min-width: 40px;
            text-align: center;
        }}
        .page-btn:hover:not(.disabled), .page-num:hover:not(.disabled) {{
            background: #667eea;
            color: white;
            border-color: #667eea;
            transform: translateY(-2px);
        }}
        .page-num.current {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-color: #667eea;
        }}
        .page-btn.disabled, .page-num.disabled {{
            color: #ccc;
            cursor: not-allowed;
            background: #f5f5f5;
            border-color: #f0f0f0;
        }}
        input[type="checkbox"] {{
            width: 18px;
            height: 18px;
            cursor: pointer;
            accent-color: #667eea;
        }}
        /* カード表示用のスタイル */
        .view-toggle {{
            display: flex;
            gap: 8px;
            margin-bottom: 16px;
        }}
        .sort-btn-asc {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
            border: none;
            height: 40px;
            box-sizing: border-box;
            display: inline-flex;
            align-items: center;
        }}
        .sort-btn-asc:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(56, 239, 125, 0.4);
        }}
        .sort-btn-desc {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            height: 40px;
            box-sizing: border-box;
            display: inline-flex;
            align-items: center;
        }}
        .sort-btn-desc:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }}
        .view-btn {{
            padding: 8px 16px;
            border: 2px solid #e0e0e0;
            background: white;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s;
            font-size: 14px;
            height: 40px;
            box-sizing: border-box;
            display: inline-flex;
            align-items: center;
        }}
        .view-btn.active {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-color: #667eea;
        }}
        .view-btn:hover:not(.active) {{
            background: #f8f9fa;
        }}
        .cards-container {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        .plan-card {{
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.07);
            transition: all 0.3s;
            border: 2px solid #f0f0f0;
            position: relative;
        }}
        .plan-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 12px 24px rgba(102, 126, 234, 0.2);
            border-color: #667eea;
        }}
        .card-checkbox {{
            position: absolute;
            top: 16px;
            left: 16px;
        }}
        .card-header {{
            margin-left: 32px;
            margin-bottom: 16px;
        }}
        .card-title {{
            font-size: 18px;
            font-weight: 700;
            color: #333;
            margin-bottom: 8px;
        }}
        .card-location {{
            color: #667eea;
            font-weight: 600;
            font-size: 14px;
        }}
        .card-body {{
            margin-top: 16px;
            padding-top: 16px;
            border-top: 1px solid #f0f0f0;
        }}
        .card-info {{
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-bottom: 16px;
        }}
        .card-info-item {{
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 14px;
            color: #666;
        }}
        .card-info-label {{
            font-weight: 600;
            color: #333;
        }}
        .card-actions {{
            display: flex;
            gap: 8px;
        }}
        .card-btn {{
            flex: 1;
            padding: 10px;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            text-decoration: none;
            text-align: center;
            font-size: 14px;
        }}
        .card-btn-primary {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}
        .card-btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }}
        .table-view {{
            display: block;
        }}
        .card-view {{
            display: none;
        }}
        .view-mode-card .table-view {{
            display: none;
        }}
        .view-mode-card .card-view {{
            display: block;
        }}
        footer {{ 
            text-align: center;
            padding: 24px;
            color: #999;
            font-size: 13px;
            background: #f8f9fa;
            border-top: 1px solid #e0e0e0;
        }}
        @media (max-width: 768px) {{
            header {{
                padding: 24px 20px;
            }}
            section {{
                padding: 20px;
            }}
            table {{
                font-size: 13px;
            }}
            th, td {{
                padding: 12px 8px;
            }}
            .cards-container {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
    <body>
        <main>
            <header>
                <h1>旅行プラン管理システム</h1>
                <div>あなたの旅行プランを簡単に管理・整理できるアプリケーションです。</div>
            </header>
            {body_html}
            <footer>© 2025 旅行プラン管理システム - あなたの旅を記録し、思い出を残す</footer>
        </main>
        <script>
            // 表示切り替え機能
            function switchView(mode) {{
                const container = document.querySelector('section');
                const buttons = document.querySelectorAll('.view-btn');
                
                buttons.forEach(btn => btn.classList.remove('active'));
                event.target.classList.add('active');
                
                if (mode === 'card') {{
                    container.classList.add('view-mode-card');
                    localStorage.setItem('viewMode', 'card');
                }} else {{
                    container.classList.remove('view-mode-card');
                    localStorage.setItem('viewMode', 'table');
                }}
            }}
            
            // ページ読み込み時に前回の表示モードを復元
            window.addEventListener('DOMContentLoaded', function() {{
                const savedMode = localStorage.getItem('viewMode');
                if (savedMode === 'card') {{
                    const cardBtn = document.querySelector('.view-btn:nth-child(2)');
                    if (cardBtn) {{
                        cardBtn.click();
                    }}
                }}
            }});
            
            // 全選択/全解除（テーブル）
            document.getElementById('selectAll')?.addEventListener('change', function() {{
                const checkboxes = document.querySelectorAll('.table-view .plan-checkbox');
                checkboxes.forEach(cb => cb.checked = this.checked);
            }});
            
            // 全選択/全解除（カード）
            document.getElementById('selectAllCard')?.addEventListener('change', function() {{
                const checkboxes = document.querySelectorAll('.card-view .plan-checkbox');
                checkboxes.forEach(cb => cb.checked = this.checked);
            }});
            
            // 個別チェックボックスの変更で全選択チェックボックスを更新
            document.querySelectorAll('.plan-checkbox').forEach(cb => {{
                cb.addEventListener('change', function() {{
                    const isTableView = this.closest('.table-view');
                    const allCheckboxes = document.querySelectorAll(isTableView ? '.table-view .plan-checkbox' : '.card-view .plan-checkbox');
                    const selectAll = document.getElementById(isTableView ? 'selectAll' : 'selectAllCard');
                    if (selectAll) {{
                        selectAll.checked = Array.from(allCheckboxes).every(c => c.checked);
                    }}
                }});
            }});
            
            // 削除時のバリデーション
            function validateDelete() {{
                const checked = document.querySelectorAll('.plan-checkbox:checked');
                if (checked.length === 0) {{
                    alert('削除するプランを選択してください');
                    return false;
                }}
                return confirm(`選択した${{checked.length}}件のプランを削除しますか？`);
            }}
            
            // 空白検索メッセージを1秒後に消す
            const emptyMsg = document.getElementById('emptySearchMsg');
            if (emptyMsg) {{
                setTimeout(() => {{
                    emptyMsg.style.transition = 'opacity 0.5s';
                    emptyMsg.style.opacity = '0';
                    setTimeout(() => emptyMsg.remove(), 500);
                }}, 1000);
            }}
            
            // スクロール位置を保存
            function saveScrollPosition() {{
                sessionStorage.setItem('scrollPosition', window.scrollY);
            }}
            
            // スクロール位置を復元
            window.addEventListener('DOMContentLoaded', function() {{
                const scrollPos = sessionStorage.getItem('scrollPosition');
                if (scrollPos) {{
                    window.scrollTo(0, parseInt(scrollPos));
                    sessionStorage.removeItem('scrollPosition');
                }}
            }});
            
            // ソートフォームにスクロール位置保存を追加
            const sortForm = document.getElementById('sortForm');
            if (sortForm) {{
                sortForm.addEventListener('submit', saveScrollPosition);
            }}
            
            // 検索フォームにスクロール位置保存を追加
            const searchForm = document.getElementById('searchForm');
            if (searchForm) {{
                searchForm.addEventListener('submit', saveScrollPosition);
            }}
            
            // ソート順トグル機能
            function toggleSortOrder() {{
                saveScrollPosition();
                const currentOrder = document.getElementById('sortOrder').value;
                const newOrder = currentOrder === 'asc' ? 'desc' : 'asc';
                document.getElementById('sortOrder').value = newOrder;
                document.getElementById('sortForm').submit();
            }}
        </script>
    </body>
</html>"""

def render_index(state):
    all_plans = state.get("plans", []) or []
    msg = state.get("message")
    page = state.get("page", 1)
    search_query = state.get("search_query", "")
    q_flg = state.get("search_flg", "")
    sort_field = state.get("sort_field", "")
    sort_order = state.get("sort_order", "asc")
    per_page = 10
    
    # 検索フィルタリング
    if search_query:
        filtered_plans = [
            p for p in all_plans
            if search_query.lower() in p.get('name', '').lower() or
               search_query.lower() in p.get('desc', '').lower() or
               search_query.lower() in p.get('location', '').lower() or
               search_query.lower() in p.get('start_date', '').lower() or
               search_query.lower() in p.get('end_date', '').lower()
        ]
    else:
        filtered_plans = all_plans
    
    # 並び替え処理
    if sort_field:
        reverse_order = (sort_order == "desc")
        if sort_field == "name":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('name', '').lower(), reverse=reverse_order)
        elif sort_field == "date":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('start_date', ''), reverse=reverse_order)
        elif sort_field == "location":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('location', '').lower(), reverse=reverse_order)
        elif sort_field == "budget":
            filtered_plans = sorted(filtered_plans, key=lambda x: int(x.get('budget', 0) or 0), reverse=reverse_order)
    
    # ページング計算
    total_count = len(filtered_plans)
    total_pages = (total_count + per_page - 1) // per_page if total_count > 0 else 1
    page = max(1, min(page, total_pages))  # ページ番号を範囲内に制限
    
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    plans = filtered_plans[start_idx:end_idx]
    
    # 元のプランリストでのインデックスを保持するために、マッピングを作成
    original_indices = []
    for plan in plans:
        for idx, orig_plan in enumerate(all_plans):
            if orig_plan is plan:
                original_indices.append(idx)
                break
    
    # テーブル表示用の行を生成
    rows = "".join(
        f"""<tr>
            <td style="text-align: center; width: 40px;">
                <input type="checkbox" name="indices" value="{original_indices[idx]}" class="plan-checkbox">
            </td>
            <td>{escape(p.get('name',''))}</td>
            <td>{escape(p.get('start_date',''))} 〜 {escape(p.get('end_date',''))}</td>
            <td>{escape(p.get('location',''))}</td>
            <td>{escape(str(p.get('budget','')) + '円')}</td>
            <td class="detail-btn-cell" style="text-align: left; padding: 8px !important;">
                <a href="/detail?index={original_indices[idx]}" style="display: inline-block; padding: 4px 12px; background-color: #2196F3; color: white; text-decoration: none; border-radius: 4px;">詳細</a>
            </td>
        </tr>"""
        for idx, p in enumerate(plans)
    )
    
    # カード表示用のHTMLを生成
    cards = "".join(
        f"""<div class="plan-card">
            <div class="card-checkbox">
                <input type="checkbox" name="indices" value="{original_indices[idx]}" class="plan-checkbox">
            </div>
            <div class="card-header">
                <div class="card-title">{escape(p.get('name',''))}</div>
                <div class="card-location">📍 {escape(p.get('location',''))}</div>
            </div>
            <div class="card-body">
                <div class="card-info">
                    <div class="card-info-item">
                        <span class="card-info-label">📅 期間:</span>
                        <span>{escape(p.get('start_date',''))} 〜 {escape(p.get('end_date',''))}</span>
                    </div>
                    <div class="card-info-item">
                        <span class="card-info-label">💰 予算:</span>
                        <span>{escape(str(p.get('budget','')) + '円')}</span>
                    </div>
                </div>
                <div class="card-actions">
                    <a href="/detail?index={original_indices[idx]}" class="card-btn card-btn-primary">詳細を見る</a>
                </div>
            </div>
        </div>"""
        for idx, p in enumerate(plans)
    )
    
    # 検索結果メッセージ
    search_result_msg = ""
    if search_query and q_flg == "1":
        search_result_msg = f'<p style="color: #1976D2;">「{escape(search_query)}」の検索結果: {total_count}件</p>'
    elif q_flg == "1" and not search_query:
        search_result_msg = '<p class="empty_search" id="emptySearchMsg" style="color: #f44336; background-color: #ffebee; padding: 8px 12px; border-radius: 4px; border: 1px solid #ef9a9a;">検索ワードが空白です。</p>' 

    # ページング情報
    page_info = ""
    if total_count > 0:
        showing_start = start_idx + 1
        showing_end = min(end_idx, total_count)
        page_info = f"<p>全{total_count}件中 {showing_start}〜{showing_end}件を表示 (ページ {page}/{total_pages})</p>"
    
    # 検索クエリと並び替えをURLパラメータに含める
    search_param = f"&q={escape(search_query)}" if search_query else ""
    sort_field_param = f"&sort_field={escape(sort_field)}" if sort_field else ""
    sort_order_param = f"&sort_order={escape(sort_order)}" if sort_order else ""
    combined_params = search_param + sort_field_param + sort_order_param
    
    # ページングナビゲーション
    pagination_html = ""
    if total_pages > 1:
        prev_disabled = "disabled" if page <= 1 else ""
        next_disabled = "disabled" if page >= total_pages else ""
        
        page_links = []
        # 前へボタン
        if page > 1:
            page_links.append(f'<a href="/?page={page-1}{combined_params}" class="page-btn">« 前へ</a>')
        else:
            page_links.append('<span class="page-btn disabled">« 前へ</span>')
        
        # ページ番号リンク
        start_page = max(1, page - 2)
        end_page = min(total_pages, page + 2)
        
        if start_page > 1:
            page_links.append(f'<a href="/?page=1{combined_params}" class="page-num">1</a>')
            if start_page > 2:
                page_links.append('<span class="page-num">...</span>')
        
        for p in range(start_page, end_page + 1):
            if p == page:
                page_links.append(f'<span class="page-num current">{p}</span>')
            else:
                page_links.append(f'<a href="/?page={p}{combined_params}" class="page-num">{p}</a>')
        
        if end_page < total_pages:
            if end_page < total_pages - 1:
                page_links.append('<span class="page-num">...</span>')
            page_links.append(f'<a href="/?page={total_pages}{combined_params}" class="page-num">{total_pages}</a>')
        
        # 次へボタン
        if page < total_pages:
            page_links.append(f'<a href="/?page={page+1}{combined_params}" class="page-btn">次へ »</a>')
        else:
            page_links.append('<span class="page-btn disabled">次へ »</span>')
        
        pagination_html = f"""
        <div class="pagination">
            {' '.join(page_links)}
        </div>"""
    
    table_html = ""
    if plans:
        table_html = f"""
        {search_result_msg}
        <div style="color: #666; font-size: 14px; margin-bottom: 12px;">
            {page_info.replace('<p>', '').replace('</p>', '') if page_info else ''}
        </div>
        <div style="display: flex; align-items: stretch; gap: 12px; margin-bottom: 16px;">
            <button type="button" class="view-btn {'sort-btn-desc' if sort_order == 'desc' else 'sort-btn-asc'}" onclick="toggleSortOrder()">
                {'降順 ↓' if sort_order == 'desc' else '昇順 ↑'}
            </button>
            <form method="GET" action="/" id="sortForm" style="margin: 0; display: flex; align-items: stretch; gap: 8px;">
                <input type="hidden" name="q" value="{escape(search_query)}">
                <input type="hidden" name="sort_order" id="sortOrder" value="{escape(sort_order)}">
                <select name="sort_field" class="sort-select" onchange="document.getElementById('sortForm').submit();">
                    <option value="">並び替え項目</option>
                    <option value="name" {'selected' if sort_field == 'name' else ''}>プラン名</option>
                    <option value="date" {'selected' if sort_field == 'date' else ''}>日付</option>
                    <option value="location" {'selected' if sort_field == 'location' else ''}>場所</option>
                    <option value="budget" {'selected' if sort_field == 'budget' else ''}>予算</option>
                </select>
            </form>
            <div class="view-toggle" style="display: flex; gap: 8px;">
                <button type="button" class="view-btn active" onclick="switchView('table')">📊 テーブル</button>
                <button type="button" class="view-btn" onclick="switchView('card')">🎴 カード</button>
            </div>
        </div>
        <form method="POST" action="/delete-multiple" id="deleteForm">
            <div class="table-view">
                <table>
                    <thead>
                        <tr>
                            <th style="text-align: center; width: 40px;">選択</th>
                            <th>プラン名</th>
                            <th>期間</th>
                            <th>場所</th>
                            <th>予算</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows}
                    </tbody>
                </table>
            </div>
            <div class="card-view">
                <div class="cards-container">
                    {cards}
                </div>
            </div>
        </form>
        {pagination_html}"""
    elif search_query:
        table_html = f'<p class="empty">「{escape(search_query)}」に一致するプランが見つかりませんでした。</p>'
    else:
        table_html = '<p class="empty">まだプランはありません。</p>'
    
    msg_html = f'<p class="msg">{escape(msg)}</p>' if msg else ''
    
    delete_button_disabled = "" if plans else "disabled"
    
    table = f"""
    <section>
        <h2>✈️ 旅行プラン一覧</h2>
        {msg_html}
        <div class="search-bar">
            <form method="GET" action="/" id="searchForm" style="display: flex; gap: 8px; margin-bottom: 16px;">
                <input type="hidden" name="q_flg" value="1">
                <input type="text" name="q" value="{escape(search_query)}" placeholder="🔍 プラン名、場所、日付で検索...">
                <button type="submit" class="btn btn-primary">検索</button>
            </form>
            <div class="action-buttons">
                <a href="/deleted" class="btn btn-secondary">🗑️ 削除済み一覧</a>
                <a href="/add" class="btn btn-success">+ 新規登録</a>
                <button type="submit" form="deleteForm" class="btn btn-danger" {delete_button_disabled} onclick="return validateDelete()">選択項目を削除</button>
                <a href="/calendar" class="btn btn-calendar">📅 カレンダー</a>
                <a href="/export" class="btn btn-export">💾 JSON</a>
                <a href="/export/csv" class="btn btn-export">📊 CSV</a>
            </div>
        </div>
        {table_html}
    </section>
    """
    
    return _base("トップ", table)

def render_not_found(path="/"):
    body = f"""
    <h2>Not Found</h2>
    <p>指定のパスは見つかりません: <code>{escape(path)}</code></p>
    """
    return _base("404 Not Found", body)

def render_error_page(title="Error", detail=""):
    body = f"""
    <h2>{escape(title)}</h2>
    <p class='error'>{escape(detail)}</p>
    """
    return _base(title, body)
