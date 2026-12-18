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

class AdCampaignGet(
    AbstractCrudObject,
):

    def __init__(self, fbid=None, parent_id=None, api=None):
        self._isAdCampaignGet = True
        super(AdCampaignGet, self).__init__(fbid, parent_id, api)

    class Field(AbstractObject.Field):
        account_id = 'account_id'
        activities = 'activities'
        ad_set_goal = 'ad_set_goal'
        adlabels = 'adlabels'
        adset_schedule = 'adset_schedule'
        anchor_event_attribution_window_days = 'anchor_event_attribution_window_days'
        asset_feed_id = 'asset_feed_id'
        attribution_count_type = 'attribution_count_type'
        attribution_spec = 'attribution_spec'
        automatic_manual_state = 'automatic_manual_state'
        bid_adjustments = 'bid_adjustments'
        bid_amount = 'bid_amount'
        bid_constraints = 'bid_constraints'
        bid_info = 'bid_info'
        bid_schedules = 'bid_schedules'
        bid_strategy = 'bid_strategy'
        billing_event = 'billing_event'
        brand_safety_config = 'brand_safety_config'
        budget_remaining = 'budget_remaining'
        campaign = 'campaign'
        campaign_actions = 'campaign_actions'
        campaign_active_time = 'campaign_active_time'
        campaign_attribution = 'campaign_attribution'
        campaign_goal = 'campaign_goal'
        campaign_id = 'campaign_id'
        configured_status = 'configured_status'
        contextual_bundling_spec = 'contextual_bundling_spec'
        conversion_pixel_id = 'conversion_pixel_id'
        created_time = 'created_time'
        creative_sequence = 'creative_sequence'
        creative_sequence_repetition_pattern = 'creative_sequence_repetition_pattern'
        daily_budget = 'daily_budget'
        daily_min_spend_target = 'daily_min_spend_target'
        daily_spend_cap = 'daily_spend_cap'
        delivery_estimate = 'delivery_estimate'
        destination_type = 'destination_type'
        dsa_beneficiary = 'dsa_beneficiary'
        dsa_payor = 'dsa_payor'
        effective_status = 'effective_status'
        end_time = 'end_time'
        existing_customer_budget_percentage = 'existing_customer_budget_percentage'
        frequency_control_specs = 'frequency_control_specs'
        has_active_aco_autoflow_ad = 'has_active_aco_autoflow_ad'
        has_active_da_aco_ad = 'has_active_da_aco_ad'
        has_bid_schedules_enabled = 'has_bid_schedules_enabled'
        id = 'id'
        instagram_user_id = 'instagram_user_id'
        is_autobid = 'is_autobid'
        is_average_price_pacing = 'is_average_price_pacing'
        is_ba_skip_delayed_eligible = 'is_ba_skip_delayed_eligible'
        is_budget_schedule_enabled = 'is_budget_schedule_enabled'
        is_dc_follow_optimized = 'is_dc_follow_optimized'
        is_dynamic_creative = 'is_dynamic_creative'
        is_dynamic_creative_format_automation = 'is_dynamic_creative_format_automation'
        is_dynamic_creative_optimization = 'is_dynamic_creative_optimization'
        is_incremental_attribution_enabled = 'is_incremental_attribution_enabled'
        is_organic_ad_joint_optimized = 'is_organic_ad_joint_optimized'
        is_sequenced_conversion_creation = 'is_sequenced_conversion_creation'
        issues_info = 'issues_info'
        learning_stage_info = 'learning_stage_info'
        lifetime_budget = 'lifetime_budget'
        lifetime_imps = 'lifetime_imps'
        lifetime_min_spend_target = 'lifetime_min_spend_target'
        lifetime_spend_cap = 'lifetime_spend_cap'
        lifetime_target_spend = 'lifetime_target_spend'
        live_video_ad_campaign_config = 'live_video_ad_campaign_config'
        max_budget_spend_percentage = 'max_budget_spend_percentage'
        min_budget_spend_percentage = 'min_budget_spend_percentage'
        minimum_budget_required = 'minimum_budget_required'
        multi_event_conversion_attribution_window_seconds = 'multi_event_conversion_attribution_window_seconds'
        multi_optimization_goal_weight = 'multi_optimization_goal_weight'
        name = 'name'
        neko_has_mixed_promoted_objects = 'neko_has_mixed_promoted_objects'
        neko_promoted_object_id = 'neko_promoted_object_id'
        neko_promoted_object_url = 'neko_promoted_object_url'
        optimization_goal = 'optimization_goal'
        optimization_path = 'optimization_path'
        optimization_sub_event = 'optimization_sub_event'
        pacing_type = 'pacing_type'
        placement_soft_opt_out = 'placement_soft_opt_out'
        product_delivery_preference = 'product_delivery_preference'
        promoted_object = 'promoted_object'
        recommendations = 'recommendations'
        recurring_budget_semantics = 'recurring_budget_semantics'
        regional_regulated_categories = 'regional_regulated_categories'
        regional_regulation_identities = 'regional_regulation_identities'
        review_feedback = 'review_feedback'
        rf_prediction_id = 'rf_prediction_id'
        source_adset_id = 'source_adset_id'
        special_ad_categories = 'special_ad_categories'
        start_time = 'start_time'
        status = 'status'
        targeting = 'targeting'
        targeting_optimization_types = 'targeting_optimization_types'
        targetingsentencelines = 'targetingsentencelines'
        time_based_ad_rotation_id_blocks = 'time_based_ad_rotation_id_blocks'
        time_based_ad_rotation_intervals = 'time_based_ad_rotation_intervals'
        top_observations = 'top_observations'
        updated_time = 'updated_time'
        use_new_app_click = 'use_new_app_click'
        use_upstream_event = 'use_upstream_event'
        value_rule_set_id = 'value_rule_set_id'
        value_rules_applied = 'value_rules_applied'

    _field_types = {
        'account_id': 'int',
        'activities': 'object',
        'ad_set_goal': 'object',
        'adlabels': 'list<object>',
        'adset_schedule': 'list<object>',
        'anchor_event_attribution_window_days': 'int',
        'asset_feed_id': 'int',
        'attribution_count_type': 'string',
        'attribution_spec': 'list<object>',
        'automatic_manual_state': 'string',
        'bid_adjustments': 'object',
        'bid_amount': 'int',
        'bid_constraints': 'object',
        'bid_info': 'map<int, int>',
        'bid_schedules': 'list<object>',
        'bid_strategy': 'string',
        'billing_event': 'string',
        'brand_safety_config': 'object',
        'budget_remaining': 'string',
        'campaign': 'object',
        'campaign_actions': 'object',
        'campaign_active_time': 'string',
        'campaign_attribution': 'string',
        'campaign_goal': 'object',
        'campaign_id': 'int',
        'configured_status': 'string',
        'contextual_bundling_spec': 'object',
        'conversion_pixel_id': 'int',
        'created_time': 'mixed',
        'creative_sequence': 'list<string>',
        'creative_sequence_repetition_pattern': 'string',
        'daily_budget': 'string',
        'daily_min_spend_target': 'string',
        'daily_spend_cap': 'string',
        'delivery_estimate': 'object',
        'destination_type': 'string',
        'dsa_beneficiary': 'string',
        'dsa_payor': 'string',
        'effective_status': 'string',
        'end_time': 'mixed',
        'existing_customer_budget_percentage': 'int',
        'frequency_control_specs': 'list<object>',
        'has_active_aco_autoflow_ad': 'bool',
        'has_active_da_aco_ad': 'bool',
        'has_bid_schedules_enabled': 'bool',
        'id': 'int',
        'instagram_user_id': 'int',
        'is_autobid': 'bool',
        'is_average_price_pacing': 'bool',
        'is_ba_skip_delayed_eligible': 'bool',
        'is_budget_schedule_enabled': 'bool',
        'is_dc_follow_optimized': 'bool',
        'is_dynamic_creative': 'bool',
        'is_dynamic_creative_format_automation': 'bool',
        'is_dynamic_creative_optimization': 'bool',
        'is_incremental_attribution_enabled': 'bool',
        'is_organic_ad_joint_optimized': 'bool',
        'is_sequenced_conversion_creation': 'bool',
        'issues_info': 'list<object>',
        'learning_stage_info': 'object',
        'lifetime_budget': 'string',
        'lifetime_imps': 'int',
        'lifetime_min_spend_target': 'string',
        'lifetime_spend_cap': 'string',
        'lifetime_target_spend': 'object',
        'live_video_ad_campaign_config': 'object',
        'max_budget_spend_percentage': 'string',
        'min_budget_spend_percentage': 'string',
        'minimum_budget_required': 'int',
        'multi_event_conversion_attribution_window_seconds': 'int',
        'multi_optimization_goal_weight': 'string',
        'name': 'string',
        'neko_has_mixed_promoted_objects': 'bool',
        'neko_promoted_object_id': 'int',
        'neko_promoted_object_url': 'string',
        'optimization_goal': 'string',
        'optimization_path': 'list<object>',
        'optimization_sub_event': 'string',
        'pacing_type': 'list<string>',
        'placement_soft_opt_out': 'object',
        'product_delivery_preference': 'object',
        'promoted_object': 'object',
        'recommendations': 'list<object>',
        'recurring_budget_semantics': 'bool',
        'regional_regulated_categories': 'list<string>',
        'regional_regulation_identities': 'object',
        'review_feedback': 'string',
        'rf_prediction_id': 'string',
        'source_adset_id': 'string',
        'special_ad_categories': 'list<string>',
        'start_time': 'mixed',
        'status': 'string',
        'targeting': 'object',
        'targeting_optimization_types': 'list<object>',
        'targetingsentencelines': 'object',
        'time_based_ad_rotation_id_blocks': 'list<list<int>>',
        'time_based_ad_rotation_intervals': 'list<int>',
        'top_observations': 'list<string>',
        'updated_time': 'mixed',
        'use_new_app_click': 'bool',
        'use_upstream_event': 'bool',
        'value_rule_set_id': 'int',
        'value_rules_applied': 'bool',
    }
    @classmethod
    def _get_field_enum_info(cls):
        field_enum_info = {}
        return field_enum_info


