#!/usr/bin/env python3\nprint('Hello from InStock!')\n#!/usr/bin/env python3\nprint('Hello from InStock!')\n#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
InStock - 股票数据采集与分析系统
GitHub: https://github.com/Maker-Of-Future/InStock-internship
"""
import requests, json, time

class InStock:
    """股票数据采集与分析类"""
    def __init__(self):
        self.base_url = "https://query1.finance.yahoo.com/v8/finance/chart/"
    
    def get_stock_data(self, symbol):
        """获取股票实时行情"""
        url = f"{self.base_url}{symbol}"
        try:
            resp = requests.get(url, timeout=10)
            if resp.status_code == 200:
                return self._parse(resp.json(), symbol)
            print(f"获取{symbol}失败: HTTP {resp.status_code}")
        except Exception as e:
            print(f"请求异常: {e}")
    
    def _parse(self, data, symbol):
        """解析数据"""
        try:
            r = data["chart"]["result"][0]["meta"]
            return {
                "symbol": symbol,
                "price": r.get("regularMarketPrice", 0),
                "prev_close": r.get("chartPreviousClose", 0),
                "change": round(r.get("regularMarketPrice", 0) - r.get("chartPreviousClose", 0), 2),
                "time": time.strftime("%Y-%m-%d %H:%M:%S")
            }
        except:
            return None
    
    def display(self, results):
        """显示结果"""
        print("\n" + "="*50)
        print("        InStock 股票分析系统")
        print("="*50)
        for d in results:
            if d:
                print(f"\n  {d['symbol']}")
                print(f"    价格: {d['price']}  涨跌: {d['change']}")
        print(f"\n  更新: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*50)

if __name__ == "__main__":
    stock = InStock()
    symbols = ["000001.SZ", "600036.SH", "601318.SH"]
    results = [stock.get_stock_data(s) for s in symbols]
    stock.display([r for r in results if r])
    print("\n数据采集完成！")
