# مكتبة ec2_metadata للغة APL

مكتبة ec2_metadata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ec2_metadata`.

## التثبيت

```
عمار مكتبة تحميل ec2_metadata
```

أو من داخل مشروعك:

```apl
استورد ec2_metadata
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ec2_metadata`، فلازم تكون متسطبة:

```
pip install ec2-metadata
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 60، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يك_2_ميتاداتا_EC_2_ميتاداتا` | `ec2_metadata.EC2Metadata` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_افيلابيليتي_زون` | `ec2_metadata.EC2Metadata.availability_zone` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_افيلابيليتي_زون_يد` | `ec2_metadata.EC2Metadata.availability_zone_id` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_امسح_كل` | `ec2_metadata.EC2Metadata.clear_all` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_امي_لاونتش_فهرس` | `ec2_metadata.EC2Metadata.ami_launch_index` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_امي_مانيفيست_مسار` | `ec2_metadata.EC2Metadata.ami_manifest_path` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_امي_يد` | `ec2_metadata.EC2Metadata.ami_id` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_بريفات_هوستنام` | `ec2_metadata.EC2Metadata.private_hostname` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_بريفات_يبف_4` | `ec2_metadata.EC2Metadata.private_ipv4` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_بوبليك_مفاتيح` | `ec2_metadata.EC2Metadata.public_keys` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_بوبليك_هوستنام` | `ec2_metadata.EC2Metadata.public_hostname` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_بوبليك_يبف_4` | `ec2_metadata.EC2Metadata.public_ipv4` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_تاجس` | `ec2_metadata.EC2Metadata.tags` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_دومين` | `ec2_metadata.EC2Metadata.domain` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ريجيون` | `ec2_metadata.EC2Metadata.region` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ريسيرفاتيون_يد` | `ec2_metadata.EC2Metadata.reservation_id` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_سيكوريتي_جراوبس` | `ec2_metadata.EC2Metadata.security_groups` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_قسّم` | `ec2_metadata.EC2Metadata.partition` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_كيرنيل_يد` | `ec2_metadata.EC2Metadata.kernel_id` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ماك` | `ec2_metadata.EC2Metadata.mac` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_نيتورك_ينتيرفاسيس` | `ec2_metadata.EC2Metadata.network_interfaces` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_وسير_بيانات` | `ec2_metadata.EC2Metadata.user_data` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_يام_معلومات` | `ec2_metadata.EC2Metadata.iam_info` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_ليف_دورة` | `ec2_metadata.EC2Metadata.instance_life_cycle` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_نوع` | `ec2_metadata.EC2Metadata.instance_type` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_يد` | `ec2_metadata.EC2Metadata.instance_id` | دالة |
| `يك_2_ميتاداتا_EC_2_ميتاداتا_ينستانك_يدينتيتي_دوكومينت` | `ec2_metadata.EC2Metadata.instance_identity_document` | دالة |
| `يك_2_ميتاداتا_أساس_كسول_وبجيكت` | `ec2_metadata.BaseLazyObject` | دالة |
| `يك_2_ميتاداتا_أساس_كسول_وبجيكت_امسح_كل` | `ec2_metadata.BaseLazyObject.clear_all` | دالة |
| `يك_2_ميتاداتا_بوبليك_مفتاح` | `ec2_metadata.PublicKey` | دالة |
| `يك_2_ميتاداتا_بوبليك_مفتاح_وبينسش_مفتاح` | `ec2_metadata.PublicKey.openssh_key` | دالة |
| `يك_2_ميتاداتا_سبوت_ينستانك_اكتيون` | `ec2_metadata.SpotInstanceAction` | دالة |
| `يك_2_ميتاداتا_كلي_جسون_سوبكوماند` | `ec2_metadata.cli.json_subcommand` | دالة |
| `يك_2_ميتاداتا_كلي_جلب_سوبكوماند` | `ec2_metadata.cli.get_subcommand` | دالة |
| `يك_2_ميتاداتا_كلي_فاليدات_اسم` | `ec2_metadata.cli.validate_name` | دالة |
| `يك_2_ميتاداتا_كلي_مين` | `ec2_metadata.cli.main` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك` | `ec2_metadata.NetworkInterface` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_بريفات_هوستنام` | `ec2_metadata.NetworkInterface.private_hostname` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_بريفات_يبف_4_س` | `ec2_metadata.NetworkInterface.private_ipv4s` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_بوبليك_هوستنام` | `ec2_metadata.NetworkInterface.public_hostname` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_بوبليك_يبف_4_س` | `ec2_metadata.NetworkInterface.public_ipv4s` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_ديفيك_رقم` | `ec2_metadata.NetworkInterface.device_number` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_سوبنيت_يبف_4_سيدر_بلوك` | `ec2_metadata.NetworkInterface.subnet_ipv4_cidr_block` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_سوبنيت_يبف_6_سيدر_بلوكس` | `ec2_metadata.NetworkInterface.subnet_ipv6_cidr_blocks` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_سوبنيت_يد` | `ec2_metadata.NetworkInterface.subnet_id` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_سيكوريتي_جراوبس` | `ec2_metadata.NetworkInterface.security_groups` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_سيكوريتي_جمّع_يدس` | `ec2_metadata.NetworkInterface.security_group_ids` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يبف_4_سيدر_بلوك` | `ec2_metadata.NetworkInterface.vpc_ipv4_cidr_block` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يبف_4_سيدر_بلوكس` | `ec2_metadata.NetworkInterface.vpc_ipv4_cidr_blocks` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يبف_6_سيدر_بلوكس` | `ec2_metadata.NetworkInterface.vpc_ipv6_cidr_blocks` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_فبك_يد` | `ec2_metadata.NetworkInterface.vpc_id` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_ونير_يد` | `ec2_metadata.NetworkInterface.owner_id` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_يبف_4_اسوسياتيونس` | `ec2_metadata.NetworkInterface.ipv4_associations` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_يبف_6_بريفيكس` | `ec2_metadata.NetworkInterface.ipv6_prefix` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_يبف_6_س` | `ec2_metadata.NetworkInterface.ipv6s` | دالة |
| `يك_2_ميتاداتا_نيتورك_ينتيرفاك_ينتيرفاك_يد` | `ec2_metadata.NetworkInterface.interface_id` | دالة |
| `يك_2_ميتاداتا_يام_سيكوريتي_كريدينتيالس_قاموس` | `ec2_metadata.IamSecurityCredentialsDict` | دالة |
| `يك_2_ميتاداتا_يام_معلومات_قاموس` | `ec2_metadata.IamInfoDict` | دالة |
| `يك_2_ميتاداتا_ينستانك_تاجس` | `ec2_metadata.InstanceTags` | دالة |
| `يك_2_ميتاداتا_ينستانك_يدينتيتي_دوكومينت_قاموس` | `ec2_metadata.InstanceIdentityDocumentDict` | دالة |
| `يك_2_ميتاداتا_TOKEN_TTL_ثوانٍ` | `ec2_metadata.TOKEN_TTL_SECONDS` | ثابت |
| `يك_2_ميتاداتا_TOKEN_هيدير` | `ec2_metadata.TOKEN_HEADER` | ثابت |
| `يك_2_ميتاداتا_TOKEN_هيدير_TTL` | `ec2_metadata.TOKEN_HEADER_TTL` | ثابت |
