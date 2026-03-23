from mp_api.client import MPRester
from pymatgen.electronic_structure.plotter import BSPlotter

# 替换为你的 API 密钥（免费注册获取）
API_KEY = "WrRQSO7Tu6OwniU26aiXDP4xWuIRdgk2"

with MPRester(API_KEY) as mpr:
    # 获取完整能带结构 (替换 mp-id)
    bandstructure = mpr.get_bandstructure_by_material_id("mp-2131")

    # 保存数据以便后续分析
    bandstructure_json = bandstructure.to_json()

    # 将 JSON 字符串写入文件
    with open("SrN6bandstructure.json", "w") as f:
        f.write(bandstructure_json)
