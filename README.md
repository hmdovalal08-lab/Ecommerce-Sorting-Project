

Bu layihənin məqsədi e-ticarət sistemində məhsulları qiymətə görə artan ardıcıllıqla sıralamaq və üç sıralama alqoritminin performansını müqayisə etməkdir.

## İstifadə olunan alqoritmlər

- Insertion Sort
- Merge Sort
- Quick Sort

Layihədə Python-un hazır `sort()` və `sorted()` funksiyalarından istifadə edilməyib.

## Layihə faylları

- `main.py` — əsas proqram
- `sorting.py` — sıralama alqoritmləri
- `tests.py` — testlər
- `benchmark.py` — performans ölçmələri
- `plot_results.py` — qrafiklərin yaradılması
- `benchmark_results.csv` — ölçmə nəticələri
- `results.png` — performans qrafiki
- `report.docx` — layihə hesabatı

## Testlər

Aşağıdakı testlər nəzərdə tutulub:
1. Boş siyahı
2. Tək element
3. Təkrarlanan qiymətlər
4. Mənfi və sıfır qiymətlər
5. Artan ardıcıllıq
6. Azalan ardıcıllıq


Alqoritmlər 1 000, 10 000 və 100 000 element üzərində yoxlanılıb.

Giriş məlumatları:
- Random
- Ascending
- Descending

Nəticələr millisaniyə ilə ölçülüb və `results.png` qrafikində göstərilib.

Qeyd: Insertion Sort üçün 100 000 elementli Random və Descending testləri icra edilməyib.



| Alqoritm | Ən yaxşı | Orta | Ən pis |
|---|---|---|---|
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) |


## Suni intellektden istifade
Süni intellekt alqoritmlərin izahı, kodun strukturlaşdırılması və hesabatın hazırlanması prosesində köməkçi vasitə kimi istifadə edilmişdir.
