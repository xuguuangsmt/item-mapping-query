# 访问网站http://192.168.1.3:8081/
# 点击"新老品号映射关系查询"按钮
# 查询条件为空时所有映射关系查询提取存贮到oldnew.xlsx的excel文件中

import requests
import pandas as pd
import time

def fetch_and_save_mapping_data():
    """
    从API获取新老品号映射关系数据并保存到Excel文件中
    """
    url = 'http://192.168.1.22:5001/api/query/item_relation'
    
    print(f"正在请求API: {url}")
    start_time = time.time()
    
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get('code') == 200:
            items = data.get('data', [])
            total_count = data.get('count', len(items))
            
            print(f"请求成功！共获取到 {total_count} 条数据")
            
            # 转换为DataFrame
            df = pd.DataFrame(items)
            
            # 清理老品号字段中的多余空格
            if '老品号' in df.columns:
                df['老品号'] = df['老品号'].str.strip()
            
            # 重新排列列顺序，使其更合理
            columns_order = ['老品号', '老品名', '老规格', '新品号', '新品名', '新规格']
            df = df.reindex(columns=columns_order)
            
            # 保存到Excel
            output_file = 'oldnew.xlsx'
            df.to_excel(output_file, index=False, engine='openpyxl')
            
            end_time = time.time()
            print(f"数据已成功保存到 {output_file}")
            print(f"耗时: {end_time - start_time:.2f} 秒")
            print(f"Excel文件包含 {len(df)} 行数据，{len(df.columns)} 列")
            print("\n列名:", df.columns.tolist())
            
        else:
            print(f"API返回错误: {data.get('msg', '未知错误')}")
            
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {e}")
    except Exception as e:
        print(f"发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    fetch_and_save_mapping_data()
