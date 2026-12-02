# مكتبة spglib للغة APL

مجموعات التماثل البلورية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spglib`.

## التثبيت

```
عمار مكتبة تحميل spglib
```

أو من داخل مشروعك:

```apl
استورد spglib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spglib`، فلازم تكون متسطبة:

```
pip install spglib
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تماثل_خطأ_جلب_خطأ_ميساج` | `spglib.error.get_error_message` | دالة |
| `تماثل_خطأ_سبجليب_خطأ` | `spglib.error.SpglibError` | دالة |
| `تماثل_ريدوك_ديلاوني_ريدوك` | `spglib.reduce.delaunay_reduce` | دالة |
| `تماثل_ريدوك_نيجلي_ريدوك` | `spglib.reduce.niggli_reduce` | دالة |
| `تماثل_سبج_جلب_سباسيجراوب` | `spglib.spg.get_spacegroup` | دالة |
| `تماثل_سبج_جلب_سباسيجراوب_نوع` | `spglib.spg.get_spacegroup_type` | دالة |
| `تماثل_سبج_جلب_سباسيجراوب_نوع_فروم_سيميتري` | `spglib.spg.get_spacegroup_type_from_symmetry` | دالة |
| `تماثل_سبج_جلب_سيميتري` | `spglib.spg.get_symmetry` | دالة |
| `تماثل_سبج_جلب_سيميتري_داتاسيت` | `spglib.spg.get_symmetry_dataset` | دالة |
| `تماثل_سبج_جلب_سيميتري_فروم_داتاباس` | `spglib.spg.get_symmetry_from_database` | دالة |
| `تماثل_سبج_جلب_هال_رقم_فروم_سيميتري` | `spglib.spg.get_hall_number_from_symmetry` | دالة |
| `تماثل_سبج_سباك_جمّع_نوع` | `spglib.spg.SpaceGroupType` | دالة |
| `تماثل_سبج_سبجليب_داتاسيت` | `spglib.spg.SpglibDataset` | دالة |
| `تماثل_سيل_جد_بريميتيف` | `spglib.cell.find_primitive` | دالة |
| `تماثل_سيل_ريفين_سيل` | `spglib.cell.refine_cell` | دالة |
| `تماثل_سيل_ستاندارديز_سيل` | `spglib.cell.standardize_cell` | دالة |
| `تماثل_كبوينتس_جلب_ير_ريسيبروكال_ميش` | `spglib.kpoints.get_ir_reciprocal_mesh` | دالة |
| `تماثل_مسج_جلب_ماجنيتيك_سباسيجراوب_نوع` | `spglib.msg.get_magnetic_spacegroup_type` | دالة |
| `تماثل_مسج_جلب_ماجنيتيك_سباسيجراوب_نوع_فروم_سيميتري` | `spglib.msg.get_magnetic_spacegroup_type_from_symmetry` | دالة |
| `تماثل_مسج_جلب_ماجنيتيك_سيميتري` | `spglib.msg.get_magnetic_symmetry` | دالة |
| `تماثل_مسج_جلب_ماجنيتيك_سيميتري_داتاسيت` | `spglib.msg.get_magnetic_symmetry_dataset` | دالة |
| `تماثل_مسج_جلب_ماجنيتيك_سيميتري_فروم_داتاباس` | `spglib.msg.get_magnetic_symmetry_from_database` | دالة |
| `تماثل_مسج_سبجليب_ماجنيتيك_داتاسيت` | `spglib.msg.SpglibMagneticDataset` | دالة |
| `تماثل_مسج_ماجنيتيك_سباك_جمّع_نوع` | `spglib.msg.MagneticSpaceGroupType` | دالة |
| `تماثل_وتيلس_جلب_فيرسيون` | `spglib.utils.get_version` | دالة |
| `تماثل_وتيلس_سبج_جلب_فيرسيون` | `spglib.utils.spg_get_version` | دالة |
| `تماثل_وتيلس_سبج_جلب_فيرسيون_فول` | `spglib.utils.spg_get_version_full` | دالة |
| `تماثل_وتيلس_سبج_جلب_كوميت` | `spglib.utils.spg_get_commit` | دالة |
| `تماثل_وتيلس_قاموس_ينتيرفاك` | `spglib.utils.DictInterface` | دالة |
| `تماثل_OLD_ERROR_هاندلينج` | `spglib.OLD_ERROR_HANDLING` | ثابت |
| `تماثل_خطأ_OLD_ERROR_هاندلينج` | `spglib.error.OLD_ERROR_HANDLING` | ثابت |
