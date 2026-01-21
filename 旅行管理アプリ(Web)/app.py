#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Travel Plan Starter App (standard library only)

- http.server で動く最小実装
- 初期状態は「配布用」:トップ画面とヘルスチェックのみ
- 課題を通じて機能を段階的に拡張していく想定
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import json, sys, os, threading, time
import traceback
from templates import render_index, render_not_found, render_error_page
import templates_add
import templates_detail
import templates_edit
import templates_deleted
import templates_deleted_detail
import templates_calendar
import storage

APP_VERSION = "0.1.0"

def json_response(handler, obj, status=200):
    data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(data)))
    handler.end_headers()
    handler.wfile.write(data)

class AppHandler(BaseHTTPRequestHandler):
    server_version = f"TravelPlan/{APP_VERSION}"

    def do_GET(self):
        try:
            parsed = urlparse(self.path)
            if parsed.path == "/":
                # ページ番号、検索クエリ、並び替えを取得
                query_params = parse_qs(parsed.query)
                page = int(query_params.get("page", ["1"])[0])
                search_query = query_params.get("q", [""])[0].strip()
                search_flg = query_params.get("q_flg", [""])[0]
                sort_field = query_params.get("sort_field", [""])[0]
                sort_order = query_params.get("sort_order", ["asc"])[0]
                
                # 初期状態:フォームも機能もない最小画面(課題で拡張)
                html = render_index(state={
                    "message": None,
                    "plans": storage.safe_read_all(),
                    "errors": {},
                    "form": {},
                    "page": page,
                    "search_query": search_query,
                    "search_flg": search_flg,
                    "sort_field": sort_field,
                    "sort_order": sort_order
                })
                self._html_ok(html)
                return

            if parsed.path == "/health":
                now = storage.now_iso()
                return json_response(self, {"status": "ok", "version": APP_VERSION, "now": now})

            if parsed.path == "/add":
                html = templates_add.generate_html()
                self._html_ok(html)
                return

            if parsed.path == "/detail":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                    plan = storage.get_plan_by_index(index)
                    
                    if plan is None:
                        self._not_found()
                        return
                    
                    html = templates_detail.generate_html(plan, index)
                    self._html_ok(html)
                    return
                except (ValueError, IndexError):
                    self._not_found()
                    return

            if parsed.path == "/edit":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                    plan = storage.get_plan_by_index(index)
                    
                    if plan is None:
                        self._not_found()
                        return
                    
                    html = templates_edit.generate_html(plan, index)
                    self._html_ok(html)
                    return
                except (ValueError, IndexError):
                    self._not_found()
                    return

            if parsed.path == "/deleted":
                # ページ番号、検索クエリ、並び替えを取得
                query_params = parse_qs(parsed.query)
                page = int(query_params.get("page", ["1"])[0])
                search_query = query_params.get("q", [""])[0].strip()
                q_flg = query_params.get("q_flg", ["0"])[0]
                sort_field = query_params.get("sort_field", [""])[0]
                sort_order = query_params.get("sort_order", ["asc"])[0]
                
                # 削除済み一覧を表示
                html = templates_deleted.render_deleted_list(state={
                    "message": None,
                    "deleted_plans": storage.get_deleted_plans(),
                    "page": page,
                    "search_query": search_query,
                    "q_flg": q_flg,
                    "sort_field": sort_field,
                    "sort_order": sort_order
                })
                self._html_ok(html)
                return

            if parsed.path == "/deleted-detail":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                    deleted_plans = storage.get_deleted_plans()
                    
                    if not (0 <= index < len(deleted_plans)):
                        self._not_found()
                        return
                    
                    plan = deleted_plans[index]
                    html = templates_deleted_detail.generate_html(plan, index)
                    self._html_ok(html)
                    return
                except (ValueError, IndexError):
                    self._not_found()
                    return

            if parsed.path == "/calendar":
                # 年月のパラメータを取得
                from datetime import datetime
                query_params = parse_qs(parsed.query)
                year = int(query_params.get("year", [datetime.now().year])[0])
                month = int(query_params.get("month", [datetime.now().month])[0])
                
                # カレンダー表示
                html = templates_calendar.render_calendar(state={
                    "plans": storage.safe_read_all(),
                    "year": year,
                    "month": month
                })
                self._html_ok(html)
                return
            
            if parsed.path == "/export":
                # JSONエクスポート
                plans = storage.safe_read_all()
                data = json.dumps(plans, ensure_ascii=False, indent=2).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Disposition", "attachment; filename=travel_plans.json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            
            if parsed.path == "/export/csv":
                # CSVエクスポート
                import csv
                from io import StringIO
                
                plans = storage.safe_read_all()
                output = StringIO()
                writer = csv.writer(output)
                
                # ヘッダー行
                writer.writerow(["名前", "開始日", "終了日", "場所", "予算", "説明"])
                
                # データ行
                for plan in plans:
                    writer.writerow([
                        plan.get("name", ""),
                        plan.get("start_date", ""),
                        plan.get("end_date", ""),
                        plan.get("location", ""),
                        plan.get("budget", ""),
                        plan.get("desc", "")
                    ])
                
                data = output.getvalue().encode("utf-8-sig")  # BOM付きUTF-8でExcel対応
                self.send_response(200)
                self.send_header("Content-Type", "text/csv; charset=utf-8")
                self.send_header("Content-Disposition", "attachment; filename=travel_plans.csv")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

            # 配布時点ではそれ以外は未実装
            self._not_found()
        except Exception as e:
            traceback.print_exc()
            html = render_error_page(title="Internal Server Error", detail=str(e))
            self._html(html, status=500)

    def do_POST(self):
        try:
            parsed = urlparse(self.path)
            
            if parsed.path == "/add":
                # フォームデータを取得
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length).decode('utf-8')
                form_data = parse_qs(post_data)
                
                # データを整形
                plan = {
                    "name": form_data.get("name", [""])[0].strip(),
                    "start_date": form_data.get("start_date", [""])[0].strip(),
                    "end_date": form_data.get("end_date", [""])[0].strip(),
                    "location": form_data.get("location", [""])[0].strip(),
                    "budget": form_data.get("budget", [""])[0].strip(),
                    "desc": form_data.get("desc", [""])[0].strip()
                }
                
                # バリデーション
                errors = {}
                if not plan["name"]:
                    errors["name"] = "プラン名は必須です"
                if not plan["start_date"]:
                    errors["start_date"] = "開始日は必須です"
                if not plan["end_date"]:
                    errors["end_date"] = "終了日は必須です"
                if not plan["location"]:
                    errors["location"] = "場所は必須です"
                
                # 日付の矛盾チェック
                if plan["start_date"] and plan["end_date"]:
                    if plan["start_date"] > plan["end_date"]:
                        errors["end_date"] = "終了日は開始日以降の日付を指定してください"
                
                # エラーがある場合は再表示
                if errors:
                    html = templates_add.generate_html(errors=errors, form_data=plan)
                    self._html_ok(html)
                    return
                
                # 保存処理
                if storage.save_plan(plan):
                    # 成功時はリダイレクト(PRGパターン)
                    self.send_response(303)
                    self.send_header("Location", "/")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    # 名前重複エラー
                    errors["name"] = "このプラン名は既に登録されています"
                    html = templates_add.generate_html(errors=errors, form_data=plan)
                    self._html_ok(html)
                    return
            
            if parsed.path == "/edit":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                except (ValueError, TypeError):
                    self._not_found()
                    return
                
                # 元のプランを取得
                original_plan = storage.get_plan_by_index(index)
                if original_plan is None:
                    self._not_found()
                    return
                
                # フォームデータを取得
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length).decode('utf-8')
                form_data = parse_qs(post_data)
                
                # データを整形
                plan = {
                    "name": form_data.get("name", [""])[0].strip(),
                    "start_date": form_data.get("start_date", [""])[0].strip(),
                    "end_date": form_data.get("end_date", [""])[0].strip(),
                    "location": form_data.get("location", [""])[0].strip(),
                    "budget": form_data.get("budget", [""])[0].strip(),
                    "desc": form_data.get("desc", [""])[0].strip()
                }
                
                # バリデーション
                errors = {}
                if not plan["name"]:
                    errors["name"] = "プラン名は必須です"
                if not plan["start_date"]:
                    errors["start_date"] = "開始日は必須です"
                if not plan["end_date"]:
                    errors["end_date"] = "終了日は必須です"
                if not plan["location"]:
                    errors["location"] = "場所は必須です"
                
                # 日付の矛盾チェック
                if plan["start_date"] and plan["end_date"]:
                    if plan["start_date"] > plan["end_date"]:
                        errors["end_date"] = "終了日は開始日以降の日付を指定してください"
                
                # エラーがある場合は再表示
                if errors:
                    html = templates_edit.generate_html(original_plan, index, errors=errors, form_data=plan)
                    self._html_ok(html)
                    return
                
                # 更新処理
                if storage.update_plan(index, plan):
                    # 成功時は詳細ページにリダイレクト
                    self.send_response(303)
                    self.send_header("Location", f"/detail?index={index}")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    # 名前重複エラー
                    errors["name"] = "このプラン名は既に登録されています"
                    html = templates_edit.generate_html(original_plan, index, errors=errors, form_data=plan)
                    self._html_ok(html)
                    return
            
            if parsed.path == "/delete":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                except (ValueError, TypeError):
                    self._not_found()
                    return
                
                # 削除処理
                if storage.delete_plan(index):
                    # 成功時は一覧にリダイレクト
                    self.send_response(303)
                    self.send_header("Location", "/")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    html = render_error_page(title="削除エラー", detail="プランの削除に失敗しました")
                    self._html(html, status=400)
                    return
            
            if parsed.path == "/delete-multiple":
                # フォームデータを取得
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length).decode('utf-8')
                form_data = parse_qs(post_data)
                
                # チェックされたインデックスを取得
                indices_str = form_data.get("indices", [])
                
                if not indices_str:
                    html = render_error_page(title="削除エラー", detail="削除するプランが選択されていません")
                    self._html(html, status=400)
                    return
                
                try:
                    # インデックスを整数に変換してソート(降順)
                    indices = sorted([int(idx) for idx in indices_str], reverse=True)
                except (ValueError, TypeError):
                    html = render_error_page(title="削除エラー", detail="無効なデータが送信されました")
                    self._html(html, status=400)
                    return
                
                # 一括削除処理(降順で処理することでインデックスのずれを防ぐ)
                success_count = 0
                
                for index in indices:
                    if storage.delete_plan(index):
                        success_count += 1
                
                # 成功時は一覧にリダイレクト
                if success_count > 0:
                    self.send_response(303)
                    self.send_header("Location", "/")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    html = render_error_page(title="削除エラー", detail="プランの削除に失敗しました")
                    self._html(html, status=400)
                    return
            
            if parsed.path == "/restore":
                # フォームデータを取得
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length).decode('utf-8')
                form_data = parse_qs(post_data)
                
                # チェックされたインデックスを取得
                indices_str = form_data.get("indices", [])
                
                if not indices_str:
                    html = render_error_page(title="復活エラー", detail="復活するプランが選択されていません")
                    self._html(html, status=400)
                    return
                
                try:
                    # インデックスを整数に変換してソート(降順)
                    indices = sorted([int(idx) for idx in indices_str], reverse=True)
                except (ValueError, TypeError):
                    html = render_error_page(title="復活エラー", detail="無効なデータが送信されました")
                    self._html(html, status=400)
                    return
                
                # 一括復活処理(降順で処理することでインデックスのずれを防ぐ)
                failed_names = []
                success_count = 0
                
                for index in indices:
                    if storage.restore_plan(index):
                        success_count += 1
                    else:
                        # 失敗した場合は名前を記録
                        deleted_plans = storage.get_deleted_plans()
                        if 0 <= index < len(deleted_plans):
                            failed_names.append(deleted_plans[index].get("name", "不明"))
                
                # 結果に応じてリダイレクト
                if success_count > 0:
                    self.send_response(303)
                    self.send_header("Location", "/deleted")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    detail = "プランの復活に失敗しました"
                    if failed_names:
                        detail += f"(名前が重複している可能性があります: {', '.join(failed_names)})"
                    html = render_error_page(title="復活エラー", detail=detail)
                    self._html(html, status=400)
                    return
            
            if parsed.path == "/permanent-delete":
                # フォームデータを取得
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length).decode('utf-8')
                form_data = parse_qs(post_data)
                
                # チェックされたインデックスを取得(カンマ区切りの文字列)
                indices_str = form_data.get("indices", [""])[0]
                
                if not indices_str:
                    html = render_error_page(title="削除エラー", detail="削除するプランが選択されていません")
                    self._html(html, status=400)
                    return
                
                try:
                    # カンマ区切りの文字列を分割して整数に変換し、降順でソート
                    indices = sorted([int(idx.strip()) for idx in indices_str.split(',') if idx.strip()], reverse=True)
                except (ValueError, TypeError):
                    html = render_error_page(title="削除エラー", detail="無効なデータが送信されました")
                    self._html(html, status=400)
                    return
                
                # 一括完全削除処理(降順で処理することでインデックスのずれを防ぐ)
                success_count = 0
                
                for index in indices:
                    if storage.permanent_delete_plan(index):
                        success_count += 1
                
                # 成功時は削除済み一覧にリダイレクト
                if success_count > 0:
                    self.send_response(303)
                    self.send_header("Location", "/deleted")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    html = render_error_page(title="削除エラー", detail="プランの完全削除に失敗しました")
                    self._html(html, status=400)
                    return
            
            if parsed.path == "/restore-single":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                except (ValueError, TypeError):
                    self._not_found()
                    return
                
                # 復活処理
                if storage.restore_plan(index):
                    # 成功時は削除済み一覧にリダイレクト
                    self.send_response(303)
                    self.send_header("Location", "/deleted")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    html = render_error_page(title="復活エラー", detail="プランの復活に失敗しました(名前が重複している可能性があります)")
                    self._html(html, status=400)
                    return
            
            if parsed.path == "/permanent-delete-single":
                # クエリパラメータからインデックスを取得
                query_params = parse_qs(parsed.query)
                index_str = query_params.get("index", [""])[0]
                
                try:
                    index = int(index_str)
                except (ValueError, TypeError):
                    self._not_found()
                    return
                
                # 完全削除処理
                if storage.permanent_delete_plan(index):
                    # 成功時は削除済み一覧にリダイレクト
                    self.send_response(303)
                    self.send_header("Location", "/deleted")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    self.wfile.write(b"")
                    return
                else:
                    html = render_error_page(title="削除エラー", detail="プランの完全削除に失敗しました")
                    self._html(html, status=400)
                    return
            
            # 配布時点では未実装:課題で追加
            self._not_found()
        except Exception as e:
            traceback.print_exc()
            html = render_error_page(title="Internal Server Error", detail=str(e))
            self._html(html, status=500)

    # ---- helpers ----
    def _html_ok(self, html):
        self._html(html, status=200)

    def _html(self, html, status=200):
        data = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _not_found(self):
        html = render_not_found(path=self.path)
        self._html(html, status=404)

def run(host="127.0.0.1", port=8000):
    httpd = HTTPServer((host, port), AppHandler)
    print(f"Serving on http://{host}:{port}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()

if __name__ == "__main__":
    host = os.environ.get("APP_HOST", "127.0.0.1")
    port = int(os.environ.get("APP_PORT", "8000"))
    run(host, port)
