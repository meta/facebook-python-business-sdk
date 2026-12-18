# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.

# This source code is licensed under the license found in the
# LICENSE file in the root directory of this source tree.

from facebook_business.adobjects.abstractobject import AbstractObject
from facebook_business.adobjects.abstractcrudobject import AbstractCrudObject
from facebook_business.adobjects.objectparser import ObjectParser
from facebook_business.api import FacebookRequest
from facebook_business.typechecker import TypeChecker

"""
This class is auto-generated.

For any issues or feature requests related to this class, please let us know on
github and we'll fix in our codegen framework. We'll not be able to accept
pull request for this class.
"""

class ProductCatalogFlightItemGet(
    AbstractCrudObject,
):

    def __init__(self, fbid=None, parent_id=None, api=None):
        self._isProductCatalogFlightItemGet = True
        super(ProductCatalogFlightItemGet, self).__init__(fbid, parent_id, api)

    class Field(AbstractObject.Field):
        applinks = 'applinks'
        capabilities = 'capabilities'
        capabilities_disabled_by_user = 'capabilities_disabled_by_user'
        capabilities_rendering_catalog_manager = 'capabilities_rendering_catalog_manager'
        catalog_item_overrides = 'catalog_item_overrides'
        channels_to_integrity_status = 'channels_to_integrity_status'
        currency = 'currency'
        custom_label_0 = 'custom_label_0'
        custom_label_1 = 'custom_label_1'
        custom_label_2 = 'custom_label_2'
        custom_label_3 = 'custom_label_3'
        custom_label_4 = 'custom_label_4'
        custom_number_0 = 'custom_number_0'
        custom_number_1 = 'custom_number_1'
        custom_number_2 = 'custom_number_2'
        custom_number_3 = 'custom_number_3'
        custom_number_4 = 'custom_number_4'
        default_country = 'default_country'
        default_language_locale = 'default_language_locale'
        description = 'description'
        destination_airport = 'destination_airport'
        destination_city = 'destination_city'
        enabled_capability_to_review_status = 'enabled_capability_to_review_status'
        flight_id = 'flight_id'
        id = 'id'
        image_fetch_status = 'image_fetch_status'
        images = 'images'
        is_blackholed = 'is_blackholed'
        oneway_currency = 'oneway_currency'
        oneway_price = 'oneway_price'
        origin_airport = 'origin_airport'
        origin_city = 'origin_city'
        override_details = 'override_details'
        price = 'price'
        priority = 'priority'
        product_feed = 'product_feed'
        product_priority_0 = 'product_priority_0'
        product_priority_1 = 'product_priority_1'
        product_priority_2 = 'product_priority_2'
        product_priority_3 = 'product_priority_3'
        product_priority_4 = 'product_priority_4'
        sanitized_images = 'sanitized_images'
        sanitized_previews = 'sanitized_previews'
        tags = 'tags'
        unit_price = 'unit_price'
        url = 'url'
        url_shimmed = 'url_shimmed'
        validation_errors = 'validation_errors'
        videos_metadata = 'videos_metadata'
        visibility = 'visibility'

    class Capabilities:
        b2c_marketplace = 'B2C_MARKETPLACE'
        c2c_marketplace = 'C2C_MARKETPLACE'
        da = 'DA'
        daily_deals = 'DAILY_DEALS'
        daily_deals_legacy = 'DAILY_DEALS_LEGACY'
        ig_product_tagging = 'IG_PRODUCT_TAGGING'
        marketplace = 'MARKETPLACE'
        marketplace_ads_deprecated = 'MARKETPLACE_ADS_DEPRECATED'
        marketplace_shops = 'MARKETPLACE_SHOPS'
        mini_shops = 'MINI_SHOPS'
        offline_conversions = 'OFFLINE_CONVERSIONS'
        shops = 'SHOPS'
        universal_checkout = 'UNIVERSAL_CHECKOUT'
        whatsapp = 'WHATSAPP'

    class CapabilitiesDisabledByUser:
        b2c_marketplace = 'B2C_MARKETPLACE'
        biz_msg_ai_agent = 'BIZ_MSG_AI_AGENT'
        business_inbox_in_messenger = 'BUSINESS_INBOX_IN_MESSENGER'
        buy_on_facebook = 'BUY_ON_FACEBOOK'
        c2c_marketplace = 'C2C_MARKETPLACE'
        cpas_parent_catalog = 'CPAS_PARENT_CATALOG'
        da = 'DA'
        daily_deals = 'DAILY_DEALS'
        daily_deals_legacy = 'DAILY_DEALS_LEGACY'
        event = 'EVENT'
        event_deprecated = 'EVENT_DEPRECATED'
        groups = 'GROUPS'
        ig_onsite_shopping = 'IG_ONSITE_SHOPPING'
        ig_product_tagging = 'IG_PRODUCT_TAGGING'
        ldp = 'LDP'
        marketplace = 'MARKETPLACE'
        marketplace_ads_deprecated = 'MARKETPLACE_ADS_DEPRECATED'
        marketplace_home_rentals = 'MARKETPLACE_HOME_RENTALS'
        marketplace_home_sales = 'MARKETPLACE_HOME_SALES'
        marketplace_motors = 'MARKETPLACE_MOTORS'
        marketplace_shops = 'MARKETPLACE_SHOPS'
        mini_shops = 'MINI_SHOPS'
        neighborhoods = 'NEIGHBORHOODS'
        offline_conversions = 'OFFLINE_CONVERSIONS'
        organic_discovery = 'ORGANIC_DISCOVERY'
        profile = 'PROFILE'
        service = 'SERVICE'
        shops = 'SHOPS'
        test_capability = 'TEST_CAPABILITY'
        universal_checkout = 'UNIVERSAL_CHECKOUT'
        us_marketplace = 'US_MARKETPLACE'
        whatsapp = 'WHATSAPP'
        whatsapp_marketing_message = 'WHATSAPP_MARKETING_MESSAGE'

    class CapabilitiesRenderingCatalogManager:
        b2c_marketplace = 'B2C_MARKETPLACE'
        c2c_marketplace = 'C2C_MARKETPLACE'
        da = 'DA'
        daily_deals = 'DAILY_DEALS'
        daily_deals_legacy = 'DAILY_DEALS_LEGACY'
        ig_product_tagging = 'IG_PRODUCT_TAGGING'
        marketplace = 'MARKETPLACE'
        marketplace_ads_deprecated = 'MARKETPLACE_ADS_DEPRECATED'
        marketplace_shops = 'MARKETPLACE_SHOPS'
        mini_shops = 'MINI_SHOPS'
        offline_conversions = 'OFFLINE_CONVERSIONS'
        shops = 'SHOPS'
        universal_checkout = 'UNIVERSAL_CHECKOUT'
        whatsapp = 'WHATSAPP'

    class DisplayFormat:
        carousel_ad = 'CAROUSEL_AD'
        shops_pdp = 'SHOPS_PDP'
        single_ad = 'SINGLE_AD'

    class ImageFetchStatus:
        direct_upload = 'DIRECT_UPLOAD'
        fetched = 'FETCHED'
        fetch_failed = 'FETCH_FAILED'
        no_status = 'NO_STATUS'
        outdated = 'OUTDATED'
        partial_fetch = 'PARTIAL_FETCH'

    class Visibility:
        active = 'ACTIVE'
        archived = 'ARCHIVED'
        hidden = 'HIDDEN'
        legacy_public = 'LEGACY_PUBLIC'
        published = 'PUBLISHED'
        staging = 'STAGING'
        visible_only_with_overrides = 'VISIBLE_ONLY_WITH_OVERRIDES'
        whitelist_only = 'WHITELIST_ONLY'

    _field_types = {
        'applinks': 'object',
        'capabilities': 'list<Capabilities>',
        'capabilities_disabled_by_user': 'list<CapabilitiesDisabledByUser>',
        'capabilities_rendering_catalog_manager': 'list<CapabilitiesRenderingCatalogManager>',
        'catalog_item_overrides': 'object',
        'channels_to_integrity_status': 'object',
        'currency': 'string',
        'custom_label_0': 'string',
        'custom_label_1': 'string',
        'custom_label_2': 'string',
        'custom_label_3': 'string',
        'custom_label_4': 'string',
        'custom_number_0': 'int',
        'custom_number_1': 'int',
        'custom_number_2': 'int',
        'custom_number_3': 'int',
        'custom_number_4': 'int',
        'default_country': 'string',
        'default_language_locale': 'string',
        'description': 'string',
        'destination_airport': 'string',
        'destination_city': 'string',
        'enabled_capability_to_review_status': 'list<object>',
        'flight_id': 'string',
        'id': 'int',
        'image_fetch_status': 'ImageFetchStatus',
        'images': 'list<string>',
        'is_blackholed': 'bool',
        'oneway_currency': 'string',
        'oneway_price': 'string',
        'origin_airport': 'string',
        'origin_city': 'string',
        'override_details': 'object',
        'price': 'string',
        'priority': 'int',
        'product_feed': 'object',
        'product_priority_0': 'float',
        'product_priority_1': 'float',
        'product_priority_2': 'float',
        'product_priority_3': 'float',
        'product_priority_4': 'float',
        'sanitized_images': 'list<string>',
        'sanitized_previews': 'list<string>',
        'tags': 'list<string>',
        'unit_price': 'object',
        'url': 'string',
        'url_shimmed': 'string',
        'validation_errors': 'object',
        'videos_metadata': 'object',
        'visibility': 'Visibility',
    }
    @classmethod
    def _get_field_enum_info(cls):
        field_enum_info = {}
        field_enum_info['Capabilities'] = ProductCatalogFlightItemGet.Capabilities.__dict__.values()
        field_enum_info['CapabilitiesDisabledByUser'] = ProductCatalogFlightItemGet.CapabilitiesDisabledByUser.__dict__.values()
        field_enum_info['CapabilitiesRenderingCatalogManager'] = ProductCatalogFlightItemGet.CapabilitiesRenderingCatalogManager.__dict__.values()
        field_enum_info['DisplayFormat'] = ProductCatalogFlightItemGet.DisplayFormat.__dict__.values()
        field_enum_info['ImageFetchStatus'] = ProductCatalogFlightItemGet.ImageFetchStatus.__dict__.values()
        field_enum_info['Visibility'] = ProductCatalogFlightItemGet.Visibility.__dict__.values()
        return field_enum_info


