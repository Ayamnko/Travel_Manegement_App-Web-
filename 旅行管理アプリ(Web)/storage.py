# -*- coding: utf-8 -*-
"""
標準ライブラリのみでの簡易ストレージ。
配布時点では読み取りのみ使い、課題で保存/編集/削除を追加する。
"""
import os
import json
import datetime

_DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
_DATA_FILE = os.path.join(_DATA_DIR, "plans.json")
_DELETED_FILE = os.path.join(_DATA_DIR, "deleted.json")

##### -- backup --
_BACKUP_FILE = os.path.join(_DATA_DIR, "backups.json")
##### -- backup --

def ensure_data_file():
    if not os.path.isdir(_DATA_DIR):
        os.makedirs(_DATA_DIR, exist_ok=True)
    if not os.path.exists(_DATA_FILE):
        with open(_DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
    if not os.path.exists(_DELETED_FILE):
        with open(_DELETED_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)

    ##### -- backup --
    if not os.path.exists(_BACKUP_FILE):
        with open(_BACKUP_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
    ##### -- backup --

def safe_read_all():
    ensure_data_file()
    with open(_DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except Exception:
            return []

def save_plan(plan_data):
    """プランを保存する。名前の重複があればFalseを返す"""
    ensure_data_file()
    plans = safe_read_all()
    
    # 名前の重複チェック
    if any(p.get("name") == plan_data.get("name") for p in plans):
        return False
    
    # 新規追加
    plans.append(plan_data)
    
    # plans.jsonに保存
    with open(_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)

    ##### -- backup --
    # backups.jsonにも保存
    with open(_BACKUP_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
    ##### -- backup --
    
    return True

def get_plan_by_index(index):
    """インデックスでプランを取得する"""
    plans = safe_read_all()
    if 0 <= index < len(plans):
        return plans[index]
    return None

def update_plan(index, plan_data):
    """プランを更新する。名前の重複があればFalseを返す"""
    ensure_data_file()
    plans = safe_read_all()
    
    # インデックスの範囲チェック
    if not (0 <= index < len(plans)):
        return False
    
    # 名前の重複チェック（自分自身以外で同じ名前があるか）
    for i, p in enumerate(plans):
        if i != index and p.get("name") == plan_data.get("name"):
            return False
    
    # プランを更新
    plans[index] = plan_data
    
    # plans.jsonに保存
    with open(_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)

    ##### -- backup --
    # backups.jsonにも保存
    with open(_BACKUP_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
    ##### -- backup --
    
    return True

def delete_plan(index):
    """プランを削除する（削除済み一覧に移動）"""
    ensure_data_file()
    plans = safe_read_all()
    
    # インデックスの範囲チェック
    if not (0 <= index < len(plans)):
        return False
    
    # 削除するプランを取得
    deleted_plan = plans.pop(index)
    
    # 削除日時を追加
    deleted_plan["deleted_at"] = now_iso()
    
    # 削除済みリストを読み込み
    with open(_DELETED_FILE, "r", encoding="utf-8") as f:
        try:
            deleted_plans = json.load(f)
        except Exception:
            deleted_plans = []
    
    # 削除済みリストに追加
    deleted_plans.append(deleted_plan)
    
    # plans.jsonを更新
    with open(_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
    
    # deleted.jsonを更新
    with open(_DELETED_FILE, "w", encoding="utf-8") as f:
        json.dump(deleted_plans, f, ensure_ascii=False, indent=2)
    
    ##### -- backup --
    # backups.jsonにも保存
    with open(_BACKUP_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
    ##### -- backup --
    
    return True

def get_deleted_plans():
    """削除済みプラン一覧を取得"""
    ensure_data_file()
    with open(_DELETED_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except Exception:
            return []

def restore_plan(index):
    """削除済みプランを復活させる"""
    ensure_data_file()
    deleted_plans = get_deleted_plans()
    
    # インデックスの範囲チェック
    if not (0 <= index < len(deleted_plans)):
        return False
    
    # 復活させるプランを取得
    restored_plan = deleted_plans.pop(index)
    
    # 削除日時の情報を削除
    if "deleted_at" in restored_plan:
        del restored_plan["deleted_at"]
    
    # 現在のプランリストを読み込み
    plans = safe_read_all()
    
    # 名前の重複チェック
    if any(p.get("name") == restored_plan.get("name") for p in plans):
        # 重複する場合は削除リストに戻す
        deleted_plans.insert(index, restored_plan)
        return False
    
    # プランリストに追加
    plans.append(restored_plan)
    
    # plans.jsonを更新
    with open(_DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
    
    # deleted.jsonを更新
    with open(_DELETED_FILE, "w", encoding="utf-8") as f:
        json.dump(deleted_plans, f, ensure_ascii=False, indent=2)
    
    ##### -- backup --
    # backups.jsonにも保存
    with open(_BACKUP_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)
    ##### -- backup --
    
    return True

def permanent_delete_plan(index):
    """削除済みプランを完全に削除する"""
    ensure_data_file()
    deleted_plans = get_deleted_plans()
    
    # インデックスの範囲チェック
    if not (0 <= index < len(deleted_plans)):
        return False
    
    # プランを完全削除
    deleted_plans.pop(index)
    
    # deleted.jsonを更新
    with open(_DELETED_FILE, "w", encoding="utf-8") as f:
        json.dump(deleted_plans, f, ensure_ascii=False, indent=2)
    
    return True

def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat(timespec="seconds")

# 以降は課題で追加予定:insert/update/delete/export など
