"""مولّد تلقائياً — مكتبة transforms3d لـ APL.

مكتبة transforms3d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية transforms3d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRANSFORMS3D_FUNCS = {
    "ترانسفورمس_3_د_افينيس_ديكومبوس": "transforms3d.affines.decompose",
    "ترانسفورمس_3_د_افينيس_ديكومبوس_44": "transforms3d.affines.decompose44",
    "ترانسفورمس_3_د_افينيس_كومبوس": "transforms3d.affines.compose",
    "ترانسفورمس_3_د_اكسانجليس_اف_2_اكسانجل": "transforms3d.axangles.aff2axangle",
    "ترانسفورمس_3_د_اكسانجليس_اكسانجل_2_اف": "transforms3d.axangles.axangle2aff",
    "ترانسفورمس_3_د_اكسانجليس_اكسانجل_2_مات": "transforms3d.axangles.axangle2mat",
    "ترانسفورمس_3_د_اكسانجليس_مات_2_اكسانجل": "transforms3d.axangles.mat2axangle",
    "ترانسفورمس_3_د_تيتبريان_اكسانجل_2_يولير": "transforms3d.taitbryan.axangle2euler",
    "ترانسفورمس_3_د_تيتبريان_كوات_2_يولير": "transforms3d.taitbryan.quat2euler",
    "ترانسفورمس_3_د_تيتبريان_مات_2_يولير": "transforms3d.taitbryan.mat2euler",
    "ترانسفورمس_3_د_تيتبريان_يولير_2_اكسانجل": "transforms3d.taitbryan.euler2axangle",
    "ترانسفورمس_3_د_تيتبريان_يولير_2_كوات": "transforms3d.taitbryan.euler2quat",
    "ترانسفورمس_3_د_تيتبريان_يولير_2_مات": "transforms3d.taitbryan.euler2mat",
    "ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_انجل_اكسيس_2_كوات": "transforms3d.derivations.angle_axes.angle_axis2quat",
    "ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_انجل_اكسيس_2_مات": "transforms3d.derivations.angle_axes.angle_axis2mat",
    "ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_كوات_2_انجل_اكسيس": "transforms3d.derivations.angle_axes.quat2angle_axis",
    "ترانسفورمس_3_د_ديريفاتيونس_انجل_اكسيس_وريج_ا_2_مات": "transforms3d.derivations.angle_axes.orig_aa2mat",
    "ترانسفورمس_3_د_ديريفاتيونس_كواتيرنيونس_قمولت": "transforms3d.derivations.quaternions.qmult",
    "ترانسفورمس_3_د_ديريفاتيونس_كواتيرنيونس_كوات_2_مات": "transforms3d.derivations.quaternions.quat2mat",
    "ترانسفورمس_3_د_ديريفاتيونس_كواتيرنيونس_كوات_اراوند_اكسيس": "transforms3d.derivations.quaternions.quat_around_axis",
    "ترانسفورمس_3_د_ديريفاتيونس_وتيلس_ماتريسيس_يكوال": "transforms3d.derivations.utils.matrices_equal",
    "ترانسفورمس_3_د_ديريفاتيونس_وتيلس_ماتريكس_سيمبليفي": "transforms3d.derivations.utils.matrix_simplify",
    "ترانسفورمس_3_د_ديريفاتيونس_وتيلس_ماك_ماتريكس": "transforms3d.derivations.utils.make_matrix",
    "ترانسفورمس_3_د_ديريفاتيونس_يوليرانجليس_ز_روتاتيون": "transforms3d.derivations.eulerangles.z_rotation",
    "ترانسفورمس_3_د_ديريفاتيونس_يوليرانجليس_كس_روتاتيون": "transforms3d.derivations.eulerangles.x_rotation",
    "ترانسفورمس_3_د_ديريفاتيونس_يوليرانجليس_ي_روتاتيون": "transforms3d.derivations.eulerangles.y_rotation",
    "ترانسفورمس_3_د_ريفليكتيونس_اف_2_رفنورم": "transforms3d.reflections.aff2rfnorm",
    "ترانسفورمس_3_د_ريفليكتيونس_رفنورم_2_اف": "transforms3d.reflections.rfnorm2aff",
    "ترانسفورمس_3_د_ريفليكتيونس_رفنورم_2_مات": "transforms3d.reflections.rfnorm2mat",
    "ترانسفورمس_3_د_ريفليكتيونس_مات_2_رفنورم": "transforms3d.reflections.mat2rfnorm",
    "ترانسفورمس_3_د_زومس_اف_2_زفدير": "transforms3d.zooms.aff2zfdir",
    "ترانسفورمس_3_د_زومس_زفدير_2_اف": "transforms3d.zooms.zfdir2aff",
    "ترانسفورمس_3_د_زومس_زفدير_2_مات": "transforms3d.zooms.zfdir2mat",
    "ترانسفورمس_3_د_زومس_مات_2_زفدير": "transforms3d.zooms.mat2zfdir",
    "ترانسفورمس_3_د_شيرس_اف_2_سادن": "transforms3d.shears.aff2sadn",
    "ترانسفورمس_3_د_شيرس_سادن_2_اف": "transforms3d.shears.sadn2aff",
    "ترانسفورمس_3_د_شيرس_سادن_2_مات": "transforms3d.shears.sadn2mat",
    "ترانسفورمس_3_د_شيرس_ستريو_2_مات": "transforms3d.shears.striu2mat",
    "ترانسفورمس_3_د_شيرس_مات_2_سادن": "transforms3d.shears.mat2sadn",
    "ترانسفورمس_3_د_شيرس_ينفيرس_اوتير": "transforms3d.shears.inverse_outer",
    "ترانسفورمس_3_د_كواتيرنيونس_اكسانجل_2_كوات": "transforms3d.quaternions.axangle2quat",
    "ترانسفورمس_3_د_كواتيرنيونس_دوّر_فيكتور": "transforms3d.quaternions.rotate_vector",
    "ترانسفورمس_3_د_كواتيرنيونس_فيلبوسيتيف": "transforms3d.quaternions.fillpositive",
    "ترانسفورمس_3_د_كواتيرنيونس_قبو": "transforms3d.quaternions.qpow",
    "ترانسفورمس_3_د_كواتيرنيونس_قكونجوجات": "transforms3d.quaternions.qconjugate",
    "ترانسفورمس_3_د_كواتيرنيونس_قلوج": "transforms3d.quaternions.qlog",
    "ترانسفورمس_3_د_كواتيرنيونس_قمولت": "transforms3d.quaternions.qmult",
    "ترانسفورمس_3_د_كواتيرنيونس_قنورم": "transforms3d.quaternions.qnorm",
    "ترانسفورمس_3_د_كواتيرنيونس_قي": "transforms3d.quaternions.qeye",
    "ترانسفورمس_3_د_كواتيرنيونس_قيسونيت": "transforms3d.quaternions.qisunit",
    "ترانسفورمس_3_د_كواتيرنيونس_قيكسب": "transforms3d.quaternions.qexp",
    "ترانسفورمس_3_د_كواتيرنيونس_قينفيرس": "transforms3d.quaternions.qinverse",
    "ترانسفورمس_3_د_كواتيرنيونس_كوات_2_اكسانجل": "transforms3d.quaternions.quat2axangle",
    "ترانسفورمس_3_د_كواتيرنيونس_كوات_2_مات": "transforms3d.quaternions.quat2mat",
    "ترانسفورمس_3_د_كواتيرنيونس_مات_2_كوات": "transforms3d.quaternions.mat2quat",
    "ترانسفورمس_3_د_كواتيرنيونس_نيرلي_يكويفالينت": "transforms3d.quaternions.nearly_equivalent",
    "ترانسفورمس_3_د_وتيلس_بيرموتيد_سيجنس": "transforms3d.utils.permuted_signs",
    "ترانسفورمس_3_د_وتيلس_بيرموتيد_ويث_سيجنس": "transforms3d.utils.permuted_with_signs",
    "ترانسفورمس_3_د_وتيلس_عشوائي_ونيت_فيكتور": "transforms3d.utils.random_unit_vector",
    "ترانسفورمس_3_د_وتيلس_فيكتور_نورم": "transforms3d.utils.vector_norm",
    "ترانسفورمس_3_د_وتيلس_نورماليزيد_فيكتور": "transforms3d.utils.normalized_vector",
    "ترانسفورمس_3_د_وتيلس_ينيكوي": "transforms3d.utils.inique",
    "ترانسفورمس_3_د_يولير_TBZYX": "transforms3d.euler.TBZYX",
    "ترانسفورمس_3_د_يولير_TBZYX_مات_2_يولير": "transforms3d.euler.TBZYX.mat2euler",
    "ترانسفورمس_3_د_يولير_TBZYX_يولير_2_كوات": "transforms3d.euler.TBZYX.euler2quat",
    "ترانسفورمس_3_د_يولير_TBZYX_يولير_2_مات": "transforms3d.euler.TBZYX.euler2mat",
    "ترانسفورمس_3_د_يولير_اكسانجل_2_يولير": "transforms3d.euler.axangle2euler",
    "ترانسفورمس_3_د_يولير_كوات_2_يولير": "transforms3d.euler.quat2euler",
    "ترانسفورمس_3_د_يولير_مات_2_يولير": "transforms3d.euler.mat2euler",
    "ترانسفورمس_3_د_يولير_يولير_2_اكسانجل": "transforms3d.euler.euler2axangle",
    "ترانسفورمس_3_د_يولير_يولير_2_كوات": "transforms3d.euler.euler2quat",
    "ترانسفورمس_3_د_يولير_يولير_2_مات": "transforms3d.euler.euler2mat",
    "ترانسفورمس_3_د_يولير_يولير_فونكس": "transforms3d.euler.EulerFuncs",
    "ترانسفورمس_3_د_يولير_يولير_فونكس_اكسانجل_2_يولير": "transforms3d.euler.EulerFuncs.axangle2euler",
    "ترانسفورمس_3_د_يولير_يولير_فونكس_كوات_2_يولير": "transforms3d.euler.EulerFuncs.quat2euler",
    "ترانسفورمس_3_د_يولير_يولير_فونكس_مات_2_يولير": "transforms3d.euler.EulerFuncs.mat2euler",
    "ترانسفورمس_3_د_يولير_يولير_فونكس_يولير_2_اكسانجل": "transforms3d.euler.EulerFuncs.euler2axangle",
    "ترانسفورمس_3_د_يولير_يولير_فونكس_يولير_2_كوات": "transforms3d.euler.EulerFuncs.euler2quat",
    "ترانسفورمس_3_د_يولير_يولير_فونكس_يولير_2_مات": "transforms3d.euler.EulerFuncs.euler2mat",
}

TRANSFORMS3D_CONSTS = {
}

IMPORT_MODULES = ['transforms3d', 'transforms3d.affines', 'transforms3d.axangles', 'transforms3d.derivations.angle_axes', 'transforms3d.derivations.eulerangles', 'transforms3d.derivations.quaternions', 'transforms3d.derivations.utils', 'transforms3d.euler', 'transforms3d.quaternions', 'transforms3d.reflections', 'transforms3d.shears', 'transforms3d.taitbryan', 'transforms3d.utils', 'transforms3d.zooms']
IMPORT_CHECK = r"(?<![\w.])(?:transforms3d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRANSFORMS3D_HELP = [
    "# transforms3d - مكتبة transforms3d للغة APL",
]

_TRANSFORMS3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _transforms3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRANSFORMS3D_CONSTS:
        return TRANSFORMS3D_CONSTS[word]
    if word in TRANSFORMS3D_FUNCS:
        return TRANSFORMS3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRANSFORMS3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRANSFORMS3D_TOKEN.sub(_transforms3d_replace, text)
