#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
計算一年有幾秒
"""

def seconds_in_year(year=None, is_leap=None):
    """
    計算一年有多少秒
    
    Args:
        year: 年份（可選，用於自動判斷是否為閏年）
        is_leap: 是否為閏年（可選，True/False）
    
    Returns:
        秒數
    """
    # 判斷是否為閏年
    if is_leap is None and year is not None:
        # 閏年判斷規則：
        # 1. 能被 4 整除且不能被 100 整除
        # 2. 或能被 400 整除
        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    else:
        is_leap = is_leap or False
    
    # 計算天數
    days = 366 if is_leap else 365
    
    # 計算秒數：天數 × 24小時 × 60分鐘 × 60秒
    seconds = days * 24 * 60 * 60
    
    return seconds, days, is_leap


if __name__ == "__main__":
    print("=" * 50)
    print("一年有多少秒？")
    print("=" * 50)
    
    # 計算平年
    seconds_normal, days_normal, _ = seconds_in_year(is_leap=False)
    print(f"\n平年（365天）：{seconds_normal:,} 秒")
    
    # 計算閏年
    seconds_leap, days_leap, _ = seconds_in_year(is_leap=True)
    print(f"閏年（366天）：{seconds_leap:,} 秒")
    
    # 計算特定年份
    print(f"\n判斷特定年份是否為閏年：")
    test_years = [2024, 2025, 2026, 2000, 1900]
    for year in test_years:
        seconds, days, is_leap = seconds_in_year(year=year)
        leap_str = "是" if is_leap else "否"
        print(f"  {year}年：是閏年嗎？{leap_str} → {seconds:,} 秒")
    
    print("\n" + "=" * 50)
