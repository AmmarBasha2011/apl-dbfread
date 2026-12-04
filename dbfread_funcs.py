"""مولّد تلقائياً — مكتبة dbfread لـ APL.

مكتبة dbfread للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbfread، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBFREAD_FUNCS = {
    "دبفريد_تيست_اقرأ_اند_طول_تيست_طول": "dbfread.test_read_and_length.test_len",
    "دبفريد_تيست_اقرأ_اند_طول_تيست_قائمة": "dbfread.test_read_and_length.test_list",
    "دبفريد_تيست_فيلد_بارسير_تيست_0": "dbfread.test_field_parser.test_0",
    "دبفريد_تيست_فيلد_بارسير_تيست_B": "dbfread.test_field_parser.test_B",
    "دبفريد_تيست_فيلد_بارسير_تيست_C": "dbfread.test_field_parser.test_C",
    "دبفريد_تيست_فيلد_بارسير_تيست_D": "dbfread.test_field_parser.test_D",
    "دبفريد_تيست_فيلد_بارسير_تيست_F": "dbfread.test_field_parser.test_F",
    "دبفريد_تيست_فيلد_بارسير_تيست_I": "dbfread.test_field_parser.test_I",
    "دبفريد_تيست_فيلد_بارسير_تيست_L": "dbfread.test_field_parser.test_L",
    "دبفريد_تيست_فيلد_بارسير_تيست_M": "dbfread.test_field_parser.test_M",
    "دبفريد_تيست_فيلد_بارسير_تيست_N": "dbfread.test_field_parser.test_N",
    "دبفريد_تيست_فيلد_بارسير_تيست_O": "dbfread.test_field_parser.test_O",
    "دبفريد_تيست_فيلد_بارسير_تيست_T": "dbfread.test_field_parser.test_T",
    "دبفريد_تيست_فيلد_بارسير_تيست_Y": "dbfread.test_field_parser.test_Y",
    "دبفريد_تيست_فيلد_بارسير_تيست_هيكس_فيلد": "dbfread.test_field_parser.test_hex_field",
    "دبفريد_تيست_فيلد_بارسير_ماك_فيلد_بارسير": "dbfread.test_field_parser.make_field_parser",
    "دبفريد_تيست_فيلد_بارسير_موك_DBF": "dbfread.test_field_parser.MockDBF",
    "دبفريد_تيست_فيلد_بارسير_موك_فيلد": "dbfread.test_field_parser.MockField",
    "دبفريد_تيست_فيلد_بارسير_موك_ميمو_ملف": "dbfread.test_field_parser.MockMemoFile",
    "دبفريد_تيست_فيلد_بارسير_موك_هيدير": "dbfread.test_field_parser.MockHeader",
    "دبفريد_تيست_ميمو_تيست_ميسينج_ميموفيل": "dbfread.test_memo.test_missing_memofile",
    "دبفريد_تيست_ينفاليد_قيمة_تيست_ريبر": "dbfread.test_invalid_value.test_repr",
    "دبفريد_تيست_ينفاليد_قيمة_تيست_نوع": "dbfread.test_invalid_value.test_type",
    "دبفريد_دبف_DBF": "dbfread.dbf.DBF",
    "دبفريد_دبف_DBF_حمّل": "dbfread.dbf.DBF.load",
    "دبفريد_دبف_DBF_ونلود": "dbfread.dbf.DBF.unload",
    "دبفريد_دبف_ريكورد_مكرر": "dbfread.dbf.RecordIterator",
    "دبفريد_دبف_يكسباند_سنة": "dbfread.dbf.expand_year",
    "دبفريد_دبفيرسيونس_جلب_دبفيرسيون_نص": "dbfread.dbversions.get_dbversion_string",
    "دبفريد_ديبريكاتيد_دبف_افتح": "dbfread.deprecated_dbf.open",
    "دبفريد_ديبريكاتيد_دبف_اقرأ": "dbfread.deprecated_dbf.read",
    "دبفريد_ديبريكاتيد_دبف_ديبريكاتيد_DBF": "dbfread.deprecated_dbf.DeprecatedDBF",
    "دبفريد_ديبريكاتيد_دبف_ديبريكاتيد_DBF_حمّل": "dbfread.deprecated_dbf.DeprecatedDBF.load",
    "دبفريد_ديبريكاتيد_دبف_ديبريكاتيد_DBF_ونلود": "dbfread.deprecated_dbf.DeprecatedDBF.unload",
    "دبفريد_ستروكت_بارسير_ستروكت_بارسير": "dbfread.struct_parser.StructParser",
    "دبفريد_ستروكت_بارسير_ستروكت_بارسير_اقرأ": "dbfread.struct_parser.StructParser.read",
    "دبفريد_ستروكت_بارسير_ستروكت_بارسير_ونباك": "dbfread.struct_parser.StructParser.unpack",
    "دبفريد_فيرسيون_فيرسيون_معلومات": "dbfread.version.VersionInfo",
    "دبفريد_فيلد_بارسير_فيلد_بارسير": "dbfread.field_parser.FieldParser",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس": "dbfread.field_parser.FieldParser.parse",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_0": "dbfread.field_parser.FieldParser.parse0",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_2_B": "dbfread.field_parser.FieldParser.parse2B",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_40": "dbfread.field_parser.FieldParser.parse40",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_B": "dbfread.field_parser.FieldParser.parseB",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_C": "dbfread.field_parser.FieldParser.parseC",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_D": "dbfread.field_parser.FieldParser.parseD",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_F": "dbfread.field_parser.FieldParser.parseF",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_G": "dbfread.field_parser.FieldParser.parseG",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_I": "dbfread.field_parser.FieldParser.parseI",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_L": "dbfread.field_parser.FieldParser.parseL",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_M": "dbfread.field_parser.FieldParser.parseM",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_N": "dbfread.field_parser.FieldParser.parseN",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_O": "dbfread.field_parser.FieldParser.parseO",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_P": "dbfread.field_parser.FieldParser.parseP",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_T": "dbfread.field_parser.FieldParser.parseT",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_V": "dbfread.field_parser.FieldParser.parseV",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_بارس_Y": "dbfread.field_parser.FieldParser.parseY",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_ديكود_نص": "dbfread.field_parser.FieldParser.decode_text",
    "دبفريد_فيلد_بارسير_فيلد_بارسير_فيلد_نوع_سوبورتيد": "dbfread.field_parser.FieldParser.field_type_supported",
    "دبفريد_فيلد_بارسير_ينفاليد_قيمة": "dbfread.field_parser.InvalidValue",
    "دبفريد_كوديباجيس_جويس_ينكودينج": "dbfread.codepages.guess_encoding",
    "دبفريد_ميمو_DB_3_ميمو_ملف": "dbfread.memo.DB3MemoFile",
    "دبفريد_ميمو_DB_4_ميمو_ملف": "dbfread.memo.DB4MemoFile",
    "دبفريد_ميمو_VFP_ميمو": "dbfread.memo.VFPMemo",
    "دبفريد_ميمو_VFP_ميمو_ملف": "dbfread.memo.VFPMemoFile",
    "دبفريد_ميمو_افتح_ميموفيل": "dbfread.memo.open_memofile",
    "دبفريد_ميمو_بيكتور_ميمو": "dbfread.memo.PictureMemo",
    "دبفريد_ميمو_بيناري_ميمو": "dbfread.memo.BinaryMemo",
    "دبفريد_ميمو_جد_ميموفيل": "dbfread.memo.find_memofile",
    "دبفريد_ميمو_فاك_ميمو_ملف": "dbfread.memo.FakeMemoFile",
    "دبفريد_ميمو_ميمو_ملف": "dbfread.memo.MemoFile",
    "دبفريد_ميمو_نص_ميمو": "dbfread.memo.TextMemo",
    "دبفريد_ميمو_وبجيكت_ميمو": "dbfread.memo.ObjectMemo",
    "دبفريد_يفيليس_يبات": "dbfread.ifiles.ipat",
    "دبفريد_يفيليس_يجلوب": "dbfread.ifiles.iglob",
    "دبفريد_يفيليس_يفنماتش": "dbfread.ifiles.ifnmatch",
    "دبفريد_يفيليس_يفيند": "dbfread.ifiles.ifind",
    "دبفريد_يكسيبتيونس_DBF_نوت_فاوند": "dbfread.exceptions.DBFNotFound",
    "دبفريد_يكسيبتيونس_ميسينج_ميمو_ملف": "dbfread.exceptions.MissingMemoFile",
}

DBFREAD_CONSTS = {
    "دبفريد_فيلد_بارسير_PY2": "dbfread.field_parser.PY2",
}

IMPORT_MODULES = ['dbfread', 'dbfread.codepages', 'dbfread.dbf', 'dbfread.dbversions', 'dbfread.deprecated_dbf', 'dbfread.exceptions', 'dbfread.field_parser', 'dbfread.ifiles', 'dbfread.memo', 'dbfread.struct_parser', 'dbfread.test_field_parser', 'dbfread.test_invalid_value', 'dbfread.test_memo', 'dbfread.test_read_and_length', 'dbfread.version']
IMPORT_CHECK = r"(?<![\w.])(?:dbfread)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBFREAD_HELP = [
    "# dbfread - مكتبة dbfread للغة APL",
]

_DBFREAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbfread_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBFREAD_CONSTS:
        return DBFREAD_CONSTS[word]
    if word in DBFREAD_FUNCS:
        return DBFREAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBFREAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBFREAD_TOKEN.sub(_dbfread_replace, text)
