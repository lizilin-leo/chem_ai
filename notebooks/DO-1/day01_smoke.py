"""day01_smoke.py —— 只有一个目的：证明这套环境能解析分子、能算数。"""
import sys
import rdkit
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

print("python", sys.version.split()[0])
print("rdkit", rdkit.__version__)

# 阿司匹林，故意写成非规范形式，看 RDKit 会不会整理成唯一写法
mol = Chem.MolFromSmiles("OC(=O)c1ccccc1OC(C)=O")
assert mol is not None, "解析失败：先确认装的是 rdkit 而不是别的包"

print("canonical:", Chem.MolToSmiles(mol))
print("formula:", rdMolDescriptors.CalcMolFormula(mol))
print("MW %.2f | cLogP %.2f | TPSA %.2f" % (
    Descriptors.MolWt(mol), Descriptors.MolLogP(mol), Descriptors.TPSA(mol)))
print("HBD", rdMolDescriptors.CalcNumHBD(mol),
      "HBA", rdMolDescriptors.CalcNumHBA(mol))

# 解析失败时返回 None，不抛异常 —— 这个分支后面每天都要处理
bad = Chem.MolFromSmiles("C1CC")
print("bad ->", bad, type(bad).__name__)