# SPDX-License-Identifier: LGPL-2.1-or-later

import os
import unittest

import FreeCAD


class DefaultTemplateTest(unittest.TestCase):
    def testDefaultTemplateIsInstalled(self):
        """New Drawing falls back to this file when no template is set in the preferences"""
        template = os.path.join(
            FreeCAD.getResourceDir(),
            "Mod/TechDraw/Templates/Default_Template_A4_Landscape.svg",
        )
        self.assertTrue(os.path.isfile(template), template)
