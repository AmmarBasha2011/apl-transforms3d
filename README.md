Last updated: 2026-12-04

# مكتبة transforms3d للغة APL

مكتبة transforms3d للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `transforms3d`.

## التثبيت

```
عمار مكتبة تحميل transforms3d
```

أو من داخل مشروعك:

```apl
استورد transforms3d
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `transforms3d`، فلازم تكون متسطبة:

```
pip install transforms3d
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 79، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ترانسفورمس_3_د_افينيس_ديكومبوس` | `transforms3d.affines.decompose` | دالة |
| `ترانسفورمس_3_د_افينيس_ديكومبوس_44` | `transforms3d.affines.decompose44` | دالة |
| `ترانسفورمس_3_د_افينيس_كومبوس` | `transforms3d.affines.compose` | دالة |
| `ترانسفورمس_3_د_اكسانجليس_اف_2_اكسانجل` | `transforms3d.axangles.aff2axangle` | دالة |
| `ترانسفورمس_3_د_اكسانجليس_اكسانجل_2_اف` | `transforms3d.axangles.axangle2aff` | دالة |
| `ترانسفورمس_3_د_اكسانجليس_اكسانجل_2_مات` | `transforms3d.axangles.axangle2mat` | دالة |
| `ترانسفورمس_3_د_اكسانجليس_مات_2_اكسانجل` | `transforms3d.axangles.mat2axangle` | دالة |
| `ترانسفورمس_3_د_تيتبريان_اكسانجل_2_يولير` | `transforms3d.taitbryan.axangle2euler` | دالة |
| `ترانسفورمس_3_د_تيتبريان_كوات_2_يولير` | `transforms3d.taitbryan.quat2euler` | دالة |
| `ترانسفورمس_3_د_تيتبريان_مات_2_يولير` | `transforms3d.taitbryan.mat2euler` | دالة |
| `ترانسفورمس_3_د_تيتبريان_يولير_2_اكسانجل` | `transforms3d.taitbryan.euler2axangle` | دالة |
| `ترانسفورمس_3_د_تيتبريان_يولير_2_كوات` | `transforms3d.taitbryan.euler2quat` | دالة |
| `ترانسفورمس_3_د_تيتبريان_يولير_2_مات` | `transforms3d.taitbryan.euler2mat` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_انجل_اكسيس_2_كوات` | `transforms3d.derivations.angle_axes.angle_axis2quat` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_انجل_اكسيس_2_مات` | `transforms3d.derivations.angle_axes.angle_axis2mat` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_كوات_2_انجل_اكسيس` | `transforms3d.derivations.angle_axes.quat2angle_axis` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_وريج_ا_2_مات` | `transforms3d.derivations.angle_axes.orig_aa2mat` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_كواتيرنيونس_قمولت` | `transforms3d.derivations.quaternions.qmult` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_كواتيرنيونس_كوات_2_مات` | `transforms3d.derivations.quaternions.quat2mat` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_كواتيرنيونس_كوات_اراوند_اكسيس` | `transforms3d.derivations.quaternions.quat_around_axis` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_وتيلس_ماتريسيس_يكوال` | `transforms3d.derivations.utils.matrices_equal` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_وتيلس_ماتريكس_سيمبليفي` | `transforms3d.derivations.utils.matrix_simplify` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_وتيلس_ماك_ماتريكس` | `transforms3d.derivations.utils.make_matrix` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_يوليرانجليس_ز_روتاتيون` | `transforms3d.derivations.eulerangles.z_rotation` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_يوليرانجليس_كس_روتاتيون` | `transforms3d.derivations.eulerangles.x_rotation` | دالة |
| `ترانسفورمس_3_د_ديريفاتيونس_يوليرانجليس_ي_روتاتيون` | `transforms3d.derivations.eulerangles.y_rotation` | دالة |
| `ترانسفورمس_3_د_ريفليكتيونس_اف_2_رفنورم` | `transforms3d.reflections.aff2rfnorm` | دالة |
| `ترانسفورمس_3_د_ريفليكتيونس_رفنورم_2_اف` | `transforms3d.reflections.rfnorm2aff` | دالة |
| `ترانسفورمس_3_د_ريفليكتيونس_رفنورم_2_مات` | `transforms3d.reflections.rfnorm2mat` | دالة |
| `ترانسفورمس_3_د_ريفليكتيونس_مات_2_رفنورم` | `transforms3d.reflections.mat2rfnorm` | دالة |
| `ترانسفورمس_3_د_زومس_اف_2_زفدير` | `transforms3d.zooms.aff2zfdir` | دالة |
| `ترانسفورمس_3_د_زومس_زفدير_2_اف` | `transforms3d.zooms.zfdir2aff` | دالة |
| `ترانسفورمس_3_د_زومس_زفدير_2_مات` | `transforms3d.zooms.zfdir2mat` | دالة |
| `ترانسفورمس_3_د_زومس_مات_2_زفدير` | `transforms3d.zooms.mat2zfdir` | دالة |
| `ترانسفورمس_3_د_شيرس_اف_2_سادن` | `transforms3d.shears.aff2sadn` | دالة |
| `ترانسفورمس_3_د_شيرس_سادن_2_اف` | `transforms3d.shears.sadn2aff` | دالة |
| `ترانسفورمس_3_د_شيرس_سادن_2_مات` | `transforms3d.shears.sadn2mat` | دالة |
| `ترانسفورمس_3_د_شيرس_ستريو_2_مات` | `transforms3d.shears.striu2mat` | دالة |
| `ترانسفورمس_3_د_شيرس_مات_2_سادن` | `transforms3d.shears.mat2sadn` | دالة |
| `ترانسفورمس_3_د_شيرس_ينفيرس_اوتير` | `transforms3d.shears.inverse_outer` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_اكسانجل_2_كوات` | `transforms3d.quaternions.axangle2quat` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_دوّر_فيكتور` | `transforms3d.quaternions.rotate_vector` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_فيلبوسيتيف` | `transforms3d.quaternions.fillpositive` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قبو` | `transforms3d.quaternions.qpow` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قكونجوجات` | `transforms3d.quaternions.qconjugate` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قلوج` | `transforms3d.quaternions.qlog` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قمولت` | `transforms3d.quaternions.qmult` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قنورم` | `transforms3d.quaternions.qnorm` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قي` | `transforms3d.quaternions.qeye` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قيسونيت` | `transforms3d.quaternions.qisunit` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قيكسب` | `transforms3d.quaternions.qexp` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_قينفيرس` | `transforms3d.quaternions.qinverse` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_كوات_2_اكسانجل` | `transforms3d.quaternions.quat2axangle` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_كوات_2_مات` | `transforms3d.quaternions.quat2mat` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_مات_2_كوات` | `transforms3d.quaternions.mat2quat` | دالة |
| `ترانسفورمس_3_د_كواتيرنيونس_نيرلي_يكويفالينت` | `transforms3d.quaternions.nearly_equivalent` | دالة |
| `ترانسفورمس_3_د_وتيلس_بيرموتيد_سيجنس` | `transforms3d.utils.permuted_signs` | دالة |
| `ترانسفورمس_3_د_وتيلس_بيرموتيد_ويث_سيجنس` | `transforms3d.utils.permuted_with_signs` | دالة |
| `ترانسفورمس_3_د_وتيلس_عشوائي_ونيت_فيكتور` | `transforms3d.utils.random_unit_vector` | دالة |
| `ترانسفورمس_3_د_وتيلس_فيكتور_نورم` | `transforms3d.utils.vector_norm` | دالة |
| `ترانسفورمس_3_د_وتيلس_نورماليزيد_فيكتور` | `transforms3d.utils.normalized_vector` | دالة |
| `ترانسفورمس_3_د_وتيلس_ينيكوي` | `transforms3d.utils.inique` | دالة |
| `ترانسفورمس_3_د_يولير_TBZYX` | `transforms3d.euler.TBZYX` | دالة |
| `ترانسفورمس_3_د_يولير_TBZYX_مات_2_يولير` | `transforms3d.euler.TBZYX.mat2euler` | دالة |
| `ترانسفورمس_3_د_يولير_TBZYX_يولير_2_كوات` | `transforms3d.euler.TBZYX.euler2quat` | دالة |
| `ترانسفورمس_3_د_يولير_TBZYX_يولير_2_مات` | `transforms3d.euler.TBZYX.euler2mat` | دالة |
| `ترانسفورمس_3_د_يولير_اكسانجل_2_يولير` | `transforms3d.euler.axangle2euler` | دالة |
| `ترانسفورمس_3_د_يولير_كوات_2_يولير` | `transforms3d.euler.quat2euler` | دالة |
| `ترانسفورمس_3_د_يولير_مات_2_يولير` | `transforms3d.euler.mat2euler` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_2_اكسانجل` | `transforms3d.euler.euler2axangle` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_2_كوات` | `transforms3d.euler.euler2quat` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_2_مات` | `transforms3d.euler.euler2mat` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس` | `transforms3d.euler.EulerFuncs` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس_اكسانجل_2_يولير` | `transforms3d.euler.EulerFuncs.axangle2euler` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس_كوات_2_يولير` | `transforms3d.euler.EulerFuncs.quat2euler` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس_مات_2_يولير` | `transforms3d.euler.EulerFuncs.mat2euler` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس_يولير_2_اكسانجل` | `transforms3d.euler.EulerFuncs.euler2axangle` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس_يولير_2_كوات` | `transforms3d.euler.EulerFuncs.euler2quat` | دالة |
| `ترانسفورمس_3_د_يولير_يولير_فونكس_يولير_2_مات` | `transforms3d.euler.EulerFuncs.euler2mat` | دالة |
