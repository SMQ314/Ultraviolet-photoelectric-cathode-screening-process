from mp_api.client import MPRester
import pandas as pd
from collections import Counter

# 替换为你的 Materials Project API 密钥
API_KEY = "WrRQSO7Tu6OwniU26aiXDP4xWuIRdgk2"

# 初始化 MPRester 对象
with MPRester(API_KEY) as mpr:
    # 查询所有带隙大于 0 的材料，并且是稳定的、直接带隙的
    fields = [
        "material_id", "formula_pretty", "band_gap", "structure", "volume", "density", "density_atomic",
        "symmetry", "formation_energy_per_atom", "energy_above_hull", "is_stable", "is_gap_direct",
        "bandstructure", "dos", "total_magnetization", "bulk_modulus", "shear_modulus", "e_total", "e_ionic",
        "e_electronic", "n", "e_ij_max", "weighted_surface_energy_EV_PER_ANG2", "weighted_surface_energy",
        "weighted_work_function", "surface_anisotropy", "shape_factor", "has_reconstructed", "possible_species",
        "has_props", "theoretical", "database_IDs"
    ]
    docs = mpr.materials.summary.search(band_gap=(0, None), is_stable=True, is_metal=False,is_gap_direct=True, fields=fields)

# 定义剧毒、稀有或难以处理的元素列表
toxic_or_rare_elements = ["Hg", "Pb", "Tl", "U", "Pu", "Th", "Rn", "Ra", "Po", "At", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds", "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og"]

# 将查询结果转换为 Pandas DataFrame
data = []
for doc in docs:
    # 获取材料的结构信息
    structure = doc.structure
    # 筛选原子数小于 20 的材料
    if structure.num_sites <= 20:
        # 获取化学式
        formula = doc.formula_pretty
        # 提取化学式中的元素
        elements = ''.join(filter(str.isalpha, formula))
        # 统计不同元素的数量
        element_count = len(Counter(elements))
        # 筛选元素种类小于等于3的化合物
        if element_count <= 2:
            # 检查是否包含剧毒或稀有元素
            contains_toxic_or_rare = any(element in elements for element in toxic_or_rare_elements)
            if contains_toxic_or_rare:
                continue  # 如果包含剧毒或稀有元素，则跳过该化合物

            # 如果通过筛选，提取其他数据
            material_id = doc.material_id
            band_gap = doc.band_gap
            volume = doc.volume
            density = doc.density
            density_atomic = doc.density_atomic
            symmetry = doc.symmetry
            formation_energy_per_atom = doc.formation_energy_per_atom
            energy_above_hull = doc.energy_above_hull
            is_stable = doc.is_stable
            is_gap_direct = doc.is_gap_direct
            bandstructure = doc.bandstructure
            dos = doc.dos
            total_magnetization = doc.total_magnetization
            bulk_modulus = doc.bulk_modulus
            shear_modulus = doc.shear_modulus
            e_total = doc.e_total
            e_ionic = doc.e_ionic
            e_electronic = doc.e_electronic
            n = doc.n
            e_ij_max = doc.e_ij_max
            weighted_surface_energy_EV_PER_ANG2 = doc.weighted_surface_energy_EV_PER_ANG2
            weighted_surface_energy = doc.weighted_surface_energy
            weighted_work_function = doc.weighted_work_function
            surface_anisotropy = doc.surface_anisotropy
            shape_factor = doc.shape_factor
            has_reconstructed = doc.has_reconstructed
            possible_species = doc.possible_species
            has_props = doc.has_props
            theoretical = doc.theoretical
            database_IDs = doc.database_IDs

            # 将数据添加到列表
            data.append({
                "Material ID": material_id,
                "Formula": formula,
                "Band Gap (eV)": band_gap,
                "Volume": volume,
                "Density": density,
                "Density Atomic": density_atomic,
                "Symmetry": symmetry,
                "Formation Energy per Atom": formation_energy_per_atom,
                "Energy Above Hull": energy_above_hull,
                "Is Stable": is_stable,
                "Is Gap Direct": is_gap_direct,
                "Bandstructure": bandstructure,
                "Density of States": dos,
                "Total Magnetization": total_magnetization,
                "Bulk Modulus": bulk_modulus,
                "Shear Modulus": shear_modulus,
                "E_total": e_total,
                "E_ionic": e_ionic,
                "E_electronic": e_electronic,
                "n": n,
                "E_ij_max": e_ij_max,
                "Weighted Surface Energy (eV/Å²)": weighted_surface_energy_EV_PER_ANG2,
                "Weighted Surface Energy": weighted_surface_energy,
                "Weighted Work Function": weighted_work_function,
                "Surface Anisotropy": surface_anisotropy,
                "Shape Factor": shape_factor,
                "Has Reconstructed": has_reconstructed,
                "Possible Species": possible_species,
                "Has Props": has_props,
                "Theoretical": theoretical,
                "Database IDs": database_IDs,
            })

# 创建 DataFrame
df = pd.DataFrame(data)

# 保存到 Excel 文件
df.to_excel("D:\\excel\\du_stable_direct_gap_compounds_with_3_or_fewer_elements.xlsx", index=False)
print("数据已保存到 feijin_stable_direct_gap_compounds_with_3_or_fewer_elements.xlsx 文件中")