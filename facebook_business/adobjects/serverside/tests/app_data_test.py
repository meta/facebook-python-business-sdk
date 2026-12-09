# Copyright 2014 Facebook, Inc.

# You are hereby granted a non-exclusive, worldwide, royalty-free license to
# use, copy, modify, and distribute this software in source code or binary
# form for use in connection with the web services and APIs provided by
# Facebook.

# As with any software that integrates with the Facebook platform, your use
# of this software is subject to the Facebook Developer Principles and
# Policies [http://developers.facebook.com/policy/]. This copyright notice
# shall be included in all copies or substantial portions of the software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL
# THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
# FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
# DEALINGS IN THE SOFTWARE.

import ast
from unittest import TestCase

from facebook_business.adobjects.serverside.app_data import AppData
from facebook_business.adobjects.serverside.extended_device_info import (
    ExtendedDeviceInfo,
)


class AppDataTest(TestCase):
    def test_to_dict_with_device_info(self):
        device = ExtendedDeviceInfo(
            ext_info_version='i2', app_package_name='com.example.app'
        )
        data = AppData(application_tracking_enabled=False, extinfo=device)
        result = data.to_dict()
        self.assertFalse(result['application_tracking_enabled'])
        self.assertEqual(result['extinfo']['ext_info_version'], 'i2')
        self.assertEqual(
            result['extinfo']['app_package_name'], 'com.example.app'
        )
        self.assertEqual(ast.literal_eval(repr(device)), result['extinfo'])
        self.assertIsNone(result['receipt_data'])

    def test_string_representation(self):
        data = AppData(application_tracking_enabled=True, campaign_ids='123')
        self.assertEqual(ast.literal_eval(data.to_str()), data.to_dict())
        self.assertEqual(repr(data), data.to_str())
