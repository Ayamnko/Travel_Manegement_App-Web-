# -*- coding: utf-8 -*-
"""
削除済みプラン一覧表示のテンプレート
templates.pyを参考に削除済みプラン用に調整
"""
from html import escape

def _base_deleted(title, body_html):
    """削除済みプラン用のベーステンプレート"""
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
                <h1>旅行プラン管理システム - 削除済み</h1>
                <div>削除されたプランを管理できます。復元または完全削除が可能です。</div>
            </header>
            {body_html}
            <footer>© 2025 旅行プラン管理システム - あなたの旅を記録し、思い出を残す</footer>
        </main>
        <script>
            // 表示切り替え機能（templates.pyと同じパターン）
            function switchViewDeleted(mode) {{
                const container = document.querySelector('section');
                const buttons = document.querySelectorAll('.view-btn');
                
                buttons.forEach(btn => btn.classList.remove('active'));
                event.target.classList.add('active');
                
                if (mode === 'card') {{
                    container.classList.add('view-mode-card');
                    localStorage.setItem('viewModeDeleted', 'card');
                }} else {{
                    container.classList.remove('view-mode-card');
                    localStorage.setItem('viewModeDeleted', 'table');
                }}
            }}
            
            // ページ読み込み時に前回の表示モードを復元
            window.addEventListener('DOMContentLoaded', function() {{
                const savedMode = localStorage.getItem('viewModeDeleted');
                if (savedMode === 'card') {{
                    const cardBtn = document.querySelector('.view-btn:nth-child(2)');
                    if (cardBtn) {{
                        cardBtn.click();
                    }}
                }}
            }});
            
            // 全選択/全解除（テーブル）
            document.getElementById('selectAllDeleted')?.addEventListener('change', function() {{
                const checkboxes = document.querySelectorAll('.table-view .plan-checkbox');
                checkboxes.forEach(cb => cb.checked = this.checked);
            }});
            
            // 全選択/全解除（カード）
            document.getElementById('selectAllDeletedCard')?.addEventListener('change', function() {{
                const checkboxes = document.querySelectorAll('.card-view .plan-checkbox');
                checkboxes.forEach(cb => cb.checked = this.checked);
            }});
            
            // 個別チェックボックスの変更で全選択チェックボックスを更新
            document.querySelectorAll('.plan-checkbox').forEach(cb => {{
                cb.addEventListener('change', function() {{
                    const isTableView = this.closest('.table-view');
                    const allCheckboxes = document.querySelectorAll(isTableView ? '.table-view .plan-checkbox' : '.card-view .plan-checkbox');
                    const selectAll = document.getElementById(isTableView ? 'selectAllDeleted' : 'selectAllDeletedCard');
                    if (selectAll) {{
                        selectAll.checked = Array.from(allCheckboxes).every(c => c.checked);
                    }}
                }});
            }});
            
            // 復元時のバリデーション
            function validateRestore() {{
                const checked = document.querySelectorAll('.plan-checkbox:checked');
                if (checked.length === 0) {{
                    alert('復元するプランを選択してください');
                    return false;
                }}
                return confirm(`選択した${{checked.length}}件のプランを復元しますか？`);
            }}
            
            // 完全削除時のバリデーション
            function validatePermanentDelete() {{
                const checked = document.querySelectorAll('.plan-checkbox:checked');
                if (checked.length === 0) {{
                    alert('完全削除するプランを選択してください');
                    return false;
                }}
                return confirm(`選択した${{checked.length}}件のプランを完全に削除しますか？\\n\\nこの操作は取り消せません。`);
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
                sessionStorage.setItem('scrollPositionDeleted', window.scrollY);
            }}
            
            // スクロール位置を復元
            window.addEventListener('DOMContentLoaded', function() {{
                const scrollPos = sessionStorage.getItem('scrollPositionDeleted');
                if (scrollPos) {{
                    window.scrollTo(0, parseInt(scrollPos));
                    sessionStorage.removeItem('scrollPositionDeleted');
                }}
            }});
            
            // ソートフォームにスクロール位置保存を追加
            const sortForm = document.getElementById('sortFormDeleted');
            if (sortForm) {{
                sortForm.addEventListener('submit', saveScrollPosition);
            }}
            
            // 検索フォームにスクロール位置保存を追加
            const searchForm = document.getElementById('searchFormDeleted');
            if (searchForm) {{
                searchForm.addEventListener('submit', saveScrollPosition);
            }}
            
            // ソート順トグル機能
            function toggleSortOrderDeleted() {{
                saveScrollPosition();
                const currentOrder = document.getElementById('sortOrderDeleted').value;
                const newOrder = currentOrder === 'asc' ? 'desc' : 'asc';
                document.getElementById('sortOrderDeleted').value = newOrder;
                document.getElementById('sortFormDeleted').submit();
            }}
        </script>
    </body>
</html>"""

def render_deleted_list(state):
    """削除済みプラン一覧表示"""
    all_deleted = state.get("deleted_plans", []) or []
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
            p for p in all_deleted
            if search_query.lower() in p.get('name', '').lower() or
               search_query.lower() in p.get('desc', '').lower() or
               search_query.lower() in p.get('location', '').lower() or
               search_query.lower() in p.get('start_date', '').lower() or
               search_query.lower() in p.get('end_date', '').lower()
        ]
    else:
        filtered_plans = all_deleted
    
    # 並び替え処理
    if sort_field:
        reverse_order = (sort_order == "desc")
        if sort_field == "name":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('name', '').lower(), reverse=reverse_order)
        elif sort_field == "date":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('start_date', ''), reverse=reverse_order)
        elif sort_field == "location":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('location', '').lower(), reverse=reverse_order)
        elif sort_field == "deleted_at":
            filtered_plans = sorted(filtered_plans, key=lambda x: x.get('deleted_at', ''), reverse=reverse_order)
    
    # ページング計算
    total_count = len(filtered_plans)
    total_pages = (total_count + per_page - 1) // per_page if total_count > 0 else 1
    page = max(1, min(page, total_pages))
    
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    plans = filtered_plans[start_idx:end_idx]
    
    # 元のプランリストでのインデックスを保持
    original_indices = []
    for plan in plans:
        for idx, orig_plan in enumerate(all_deleted):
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
            <td>{escape(p.get('deleted_at',''))}</td>
            <td class="detail-btn-cell" style="text-align: left; padding: 8px !important;">
                <a href="/deleted-detail?index={original_indices[idx]}">詳細</a>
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
                        <span class="card-info-label">🗑️ 削除日:</span>
                        <span>{escape(p.get('deleted_at',''))}</span>
                    </div>
                </div>
                <div class="card-actions">
                    <a href="/deleted-detail?index={original_indices[idx]}" class="card-btn card-btn-primary">詳細を見る</a>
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
        page_links = []
        # 前へボタン
        if page > 1:
            page_links.append(f'<a href="/deleted?page={page-1}{combined_params}" class="page-btn">« 前へ</a>')
        else:
            page_links.append('<span class="page-btn disabled">« 前へ</span>')
        
        # ページ番号リンク
        start_page = max(1, page - 2)
        end_page = min(total_pages, page + 2)
        
        if start_page > 1:
            page_links.append(f'<a href="/deleted?page=1{combined_params}" class="page-num">1</a>')
            if start_page > 2:
                page_links.append('<span class="page-num">...</span>')
        
        for p in range(start_page, end_page + 1):
            if p == page:
                page_links.append(f'<span class="page-num current">{p}</span>')
            else:
                page_links.append(f'<a href="/deleted?page={p}{combined_params}" class="page-num">{p}</a>')
        
        if end_page < total_pages:
            if end_page < total_pages - 1:
                page_links.append('<span class="page-num">...</span>')
            page_links.append(f'<a href="/deleted?page={total_pages}{combined_params}" class="page-num">{total_pages}</a>')
        
        # 次へボタン
        if page < total_pages:
            page_links.append(f'<a href="/deleted?page={page+1}{combined_params}" class="page-btn">次へ »</a>')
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
            <button type="button" class="view-btn {'sort-btn-desc' if sort_order == 'desc' else 'sort-btn-asc'}" onclick="toggleSortOrderDeleted()">
                {'降順 ↓' if sort_order == 'desc' else '昇順 ↑'}
            </button>
            <form method="GET" action="/deleted" id="sortFormDeleted" style="margin: 0; display: flex; align-items: stretch; gap: 8px;">
                <input type="hidden" name="q" value="{escape(search_query)}">
                <input type="hidden" name="sort_order" id="sortOrderDeleted" value="{escape(sort_order)}">
                <select name="sort_field" class="sort-select" onchange="document.getElementById('sortFormDeleted').submit();">
                    <option value="">並び替え項目</option>
                    <option value="name" {'selected' if sort_field == 'name' else ''}>プラン名</option>
                    <option value="date" {'selected' if sort_field == 'date' else ''}>日付</option>
                    <option value="location" {'selected' if sort_field == 'location' else ''}>場所</option>
                    <option value="deleted_at" {'selected' if sort_field == 'deleted_at' else ''}>削除日</option>
                </select>
            </form>
            <div class="view-toggle" style="display: flex; gap: 8px;">
                <button type="button" class="view-btn active" onclick="switchViewDeleted('table')">📊 テーブル</button>
                <button type="button" class="view-btn" onclick="switchViewDeleted('card')">🎴 カード</button>
            </div>
        </div>
        <form method="POST" action="/restore-multiple" id="restoreForm">
            <div class="table-view">
                <table>
                    <thead>
                        <tr>
                            <th style="text-align: center; width: 40px;">
                                <input type="checkbox" id="selectAllDeleted">
                            </th>
                            <th>プラン名</th>
                            <th>期間</th>
                            <th>場所</th>
                            <th>削除日時</th>
                            <th>操作</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows}
                    </tbody>
                </table>
            </div>
            <div class="card-view">
                <div style="margin-bottom: 16px;">
                    <label style="display: inline-flex; align-items: center; gap: 8px; cursor: pointer;">
                        <input type="checkbox" id="selectAllDeletedCard">
                        <span style="font-weight: 600;">すべて選択</span>
                    </label>
                </div>
                <div class="cards-container">
                    {cards}
                </div>
            </div>
        </form>
        {pagination_html}"""
    elif search_query:
        table_html = f'<p class="empty">「{escape(search_query)}」に一致する削除済みプランが見つかりませんでした。</p>'
    else:
        table_html = '<p class="empty">削除済みプランはありません。</p>'
    
    msg_html = f'<p class="msg">{escape(msg)}</p>' if msg else ''
    
    restore_button_disabled = "" if plans else "disabled"
    delete_button_disabled = "" if plans else "disabled"
    
    content = f"""
    <section>
        <div class="deleted-notice">
            ⚠️ 削除済みプラン一覧 - ここから復元または完全削除できます
        </div>
        <h2>🗑️ 削除済みプラン</h2>
        {msg_html}
        <div class="search-bar">
            <form method="GET" action="/deleted" id="searchFormDeleted" style="display: flex; gap: 8px; margin-bottom: 16px;">
                <input type="hidden" name="q_flg" value="1">
                <input type="text" name="q" value="{escape(search_query)}" placeholder="🔍 プラン名、場所、日付で検索...">
                <button type="submit" class="btn btn-primary">検索</button>
            </form>
            <div class="action-buttons">
                <a href="/" class="btn btn-secondary">← 一覧に戻る</a>
                <button type="submit" form="restoreForm" class="btn btn-success" {restore_button_disabled} onclick="return validateRestore()">選択項目を復元</button>
                <button type="submit" form="deleteForm" class="btn btn-danger" {delete_button_disabled} onclick="return validatePermanentDelete()">選択項目を完全削除</button>
            </div>
        </div>
        {table_html}
    </section>
    """
    
    # 完全削除用のフォームを追加
    if plans:
        content = content.replace('</section>', f"""
        <form method="POST" action="/permanent-delete-multiple" id="deleteForm" style="display: none;">
            {' '.join(f'<input type="checkbox" name="indices" value="{idx}" checked style="display:none;">' for idx in original_indices)}
        </form>
        </section>""")
    
    return _base_deleted("削除済みプラン一覧", content)

def render_deleted_detail(plan, index):
    """削除済みプラン詳細表示（templates_deleted_detail.pyの機能を統合）"""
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
