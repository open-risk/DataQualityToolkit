# encoding: utf-8

# (c) 2018-2026 Open Risk, all rights reserved
#
# DataQualityToolkit is licensed under the Apache 2.0 license a copy of which is included
# in the source distribution of TransitionMatrix. This is notwithstanding any licenses of
# third-party software included in this distribution. You may not use this file except in
# compliance with the License.
#
# Unless required by applicable law or agreed to in writing, software distributed under
# the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
# either express or implied. See the License for the specific language governing permissions and
# limitations under the License.

""" This file is part of the DataQualityToolkit package.

"""

import matplotlib.pyplot as plt
import numpy as np

from DQToolkit import Rule
from DQToolkit import WikiDataSource

# Set the remote URL where we will fetch data from (obviously it must be accessible!)
url = "https://en.wikipedia.org/wiki/List_of_data_breaches"

# Instantiate a validation rule object
MyRule = Rule()
# Check the available rules
MyRule.show_rules()

MyRule.activate('R4')

# Instantiate a datasource object
MySource = WikiDataSource(url)
MySource.validate_all(MyRule)
r = []
theta = []
colors = []
dr = 0.02

# WikiDataSource stores validated columns under the first table's frame number.
columns = MySource.results[0]
for index, points in enumerate(columns.values(), start=1):
    ts = 2 * np.pi * index / len(columns)
    rs = 0.1
    for point in points:
        rs = rs + dr
        r.append(rs)
        theta.append(ts)
        colors.append('azure' if point else 'greenyellow')

fig = plt.figure(facecolor='#0B0050')
fig.suptitle('OpenCPM::DQToolkit', fontsize=20, color='azure')
ax = fig.add_subplot(111, polar=True, facecolor='#0B0050')
ax.set_xticklabels([])
ax.set_yticklabels([])
c = plt.scatter(theta, r, c=colors, s=2)
c.set_alpha(0.75)
plt.savefig('Test.png', facecolor='#0B0050')
