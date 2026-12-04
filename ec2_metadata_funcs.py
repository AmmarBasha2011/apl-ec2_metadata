"""مولّد تلقائياً — مكتبة ec2_metadata لـ APL.

مكتبة ec2_metadata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ec2_metadata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EC2_METADATA_FUNCS = {
    "يك_2_ميتاداتا_EC_2_ميتاداتا": "ec2_metadata.EC2Metadata",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_افيلابيليتي_زون": "ec2_metadata.EC2Metadata.availability_zone",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_افيلابيليتي_زون_يد": "ec2_metadata.EC2Metadata.availability_zone_id",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_امسح_كل": "ec2_metadata.EC2Metadata.clear_all",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_امي_لاونتش_فهرس": "ec2_metadata.EC2Metadata.ami_launch_index",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_امي_مانيفيست_مسار": "ec2_metadata.EC2Metadata.ami_manifest_path",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_امي_يد": "ec2_metadata.EC2Metadata.ami_id",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_بريفات_هوستنام": "ec2_metadata.EC2Metadata.private_hostname",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_بريفات_يبف_4": "ec2_metadata.EC2Metadata.private_ipv4",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_بوبليك_مفاتيح": "ec2_metadata.EC2Metadata.public_keys",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_بوبليك_هوستنام": "ec2_metadata.EC2Metadata.public_hostname",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_بوبليك_يبف_4": "ec2_metadata.EC2Metadata.public_ipv4",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_تاجس": "ec2_metadata.EC2Metadata.tags",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_دومين": "ec2_metadata.EC2Metadata.domain",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ريجيون": "ec2_metadata.EC2Metadata.region",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ريسيرفاتيون_يد": "ec2_metadata.EC2Metadata.reservation_id",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_سيكوريتي_جراوبس": "ec2_metadata.EC2Metadata.security_groups",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_قسّم": "ec2_metadata.EC2Metadata.partition",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_كيرنيل_يد": "ec2_metadata.EC2Metadata.kernel_id",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ماك": "ec2_metadata.EC2Metadata.mac",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_نيتورك_ينتيرفاسيس": "ec2_metadata.EC2Metadata.network_interfaces",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_وسير_بيانات": "ec2_metadata.EC2Metadata.user_data",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_يام_معلومات": "ec2_metadata.EC2Metadata.iam_info",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_ليف_دورة": "ec2_metadata.EC2Metadata.instance_life_cycle",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_نوع": "ec2_metadata.EC2Metadata.instance_type",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_يد": "ec2_metadata.EC2Metadata.instance_id",
    "يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_يدينتيتي_دوكومينت": "ec2_metadata.EC2Metadata.instance_identity_document",
    "يك_2_ميتاداتا_أساس_كسول_وبجيكت": "ec2_metadata.BaseLazyObject",
    "يك_2_ميتاداتا_أساس_كسول_وبجيكت_امسح_كل": "ec2_metadata.BaseLazyObject.clear_all",
    "يك_2_ميتاداتا_بوبليك_مفتاح": "ec2_metadata.PublicKey",
    "يك_2_ميتاداتا_بوبليك_مفتاح_وبينسش_مفتاح": "ec2_metadata.PublicKey.openssh_key",
    "يك_2_ميتاداتا_سبوت_ينستانك_اكتيون": "ec2_metadata.SpotInstanceAction",
    "يك_2_ميتاداتا_كلي_جسون_سوبكوماند": "ec2_metadata.cli.json_subcommand",
    "يك_2_ميتاداتا_كلي_جلب_سوبكوماند": "ec2_metadata.cli.get_subcommand",
    "يك_2_ميتاداتا_كلي_فاليدات_اسم": "ec2_metadata.cli.validate_name",
    "يك_2_ميتاداتا_كلي_مين": "ec2_metadata.cli.main",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك": "ec2_metadata.NetworkInterface",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_بريفات_هوستنام": "ec2_metadata.NetworkInterface.private_hostname",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_بريفات_يبف_4_س": "ec2_metadata.NetworkInterface.private_ipv4s",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_بوبليك_هوستنام": "ec2_metadata.NetworkInterface.public_hostname",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_بوبليك_يبف_4_س": "ec2_metadata.NetworkInterface.public_ipv4s",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_ديفيك_رقم": "ec2_metadata.NetworkInterface.device_number",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_سوبنيت_يبف_4_سيدر_بلوك": "ec2_metadata.NetworkInterface.subnet_ipv4_cidr_block",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_سوبنيت_يبف_6_سيدر_بلوكس": "ec2_metadata.NetworkInterface.subnet_ipv6_cidr_blocks",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_سوبنيت_يد": "ec2_metadata.NetworkInterface.subnet_id",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_سيكوريتي_جراوبس": "ec2_metadata.NetworkInterface.security_groups",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_سيكوريتي_جمّع_يدس": "ec2_metadata.NetworkInterface.security_group_ids",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يبف_4_سيدر_بلوك": "ec2_metadata.NetworkInterface.vpc_ipv4_cidr_block",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يبف_4_سيدر_بلوكس": "ec2_metadata.NetworkInterface.vpc_ipv4_cidr_blocks",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يبف_6_سيدر_بلوكس": "ec2_metadata.NetworkInterface.vpc_ipv6_cidr_blocks",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يد": "ec2_metadata.NetworkInterface.vpc_id",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_ونير_يد": "ec2_metadata.NetworkInterface.owner_id",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_يبف_4_اسوسياتيونس": "ec2_metadata.NetworkInterface.ipv4_associations",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_يبف_6_بريفيكس": "ec2_metadata.NetworkInterface.ipv6_prefix",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_يبف_6_س": "ec2_metadata.NetworkInterface.ipv6s",
    "يك_2_ميتاداتا_نيتورك_ينتيرفاك_ينتيرفاك_يد": "ec2_metadata.NetworkInterface.interface_id",
    "يك_2_ميتاداتا_يام_سيكوريتي_كريدينتيالس_قاموس": "ec2_metadata.IamSecurityCredentialsDict",
    "يك_2_ميتاداتا_يام_معلومات_قاموس": "ec2_metadata.IamInfoDict",
    "يك_2_ميتاداتا_ينستانك_تاجس": "ec2_metadata.InstanceTags",
    "يك_2_ميتاداتا_ينستانك_يدينتيتي_دوكومينت_قاموس": "ec2_metadata.InstanceIdentityDocumentDict",
}

EC2_METADATA_CONSTS = {
    "يك_2_ميتاداتا_TOKEN_TTL_ثوانٍ": "ec2_metadata.TOKEN_TTL_SECONDS",
    "يك_2_ميتاداتا_TOKEN_هيدير": "ec2_metadata.TOKEN_HEADER",
    "يك_2_ميتاداتا_TOKEN_هيدير_TTL": "ec2_metadata.TOKEN_HEADER_TTL",
}

IMPORT_MODULES = ['ec2_metadata', 'ec2_metadata.cli']
IMPORT_CHECK = r"(?<![\w.])(?:ec2_metadata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EC2_METADATA_HELP = [
    "# ec2_metadata - مكتبة ec2_metadata للغة APL",
]

_EC2_METADATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ec2_metadata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EC2_METADATA_CONSTS:
        return EC2_METADATA_CONSTS[word]
    if word in EC2_METADATA_FUNCS:
        return EC2_METADATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EC2_METADATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EC2_METADATA_TOKEN.sub(_ec2_metadata_replace, text)
