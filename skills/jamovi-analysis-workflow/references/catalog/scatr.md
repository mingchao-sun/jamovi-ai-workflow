# scatr 28.17.0.0

Plots bundled with jamovi  (bundled, 8 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `jmvbar` | Bar Plot |
| `jmvbox` | Box Plot |
| `jmvhist` | Histogram |
| `scat` | Scatter Plot |
| `jmvline` | Line Plot |
| `pareto` | Pareto Plot |
| `scat` | Scatter Plot |
| `pareto` | Pareto Plot |

## `jmvbar`: Bar Plot

Menu: . > Bar Plot

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `mode` | List | categorical | categorical, continuous, counts | Variable type |
| `catvar` | Variable | null | column: factor | Categorical Variable |
| `catgroup` | Variable | null | column: factor | Grouping Variable |
| `convar` | Variable | null | column: numeric | Continuous Variable |
| `congroup1` | Variable | null | column: factor | Grouping Variable 1 |
| `congroup2` | Variable | null | column: factor | Grouping Variable 2 |
| `counts` | Variable | null | column: numeric | Counts |
| `countsLabels` | Variable | null | column: factor | Labels |
| `countsgroup` | Variable | null | column: factor | Grouping Variable |
| `flipAxes` | Bool | false |  | Flip axes |
| `naOmit` | Bool | false |  | Exclude cases listwise |
| `barWidth` | Number | 0.9 | 0.. | Width |
| `valueLabels` | Bool | false |  | Value labels |
| `errorBars` | List | none | none, sd, se, ci | Error bars |
| `ciWidth` | Number | 95 | 0..100 | Width |
| `errorBarWidth` | Number | 0.1 | 0.. | Error bar width |
| `errorBarSize` | Number | 0.5 | 0.. | Error bar line size |
| `title` | String |  |  | Title text |
| `titleAlign` | List | center | left, center, right | Align |
| `titleFontSize` | Number | 16 |  | Font size |
| `titleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `subtitle` | String |  |  | Title text |
| `subtitleAlign` | List | left | left, center, right | Align |
| `subtitleFontSize` | Number | 16 |  | Font size |
| `subtitleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `caption` | String |  |  | Title text |
| `captionAlign` | List | right | left, center, right | Align |
| `captionFontSize` | Number | 12 |  | Font size |
| `captionFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `xLabel` | String |  |  | Title text |
| `xLabelAlign` | List | center | left, center, right | Align |
| `xLabelFontSize` | Number | 16 |  | Font size |
| `xLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `yLabel` | String |  |  | Title text |
| `yLabelAlign` | List | center | left, center, right | Align |
| `yLabelFontSize` | Number | 16 |  | Font size |
| `yLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `titleType` | List | title | title, subtitle, caption, xTitle, yTitle |  |
| `yAxisLabelFontSize` | Number | 12 |  | Label font size |
| `yAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `yAxisRangeType` | List | auto | auto, manual | Y-Axis Range |
| `yAxisRangeMin` | Number | 0 |  | Min |
| `yAxisRangeMax` | Number | 10 |  | Max |
| `xAxisLabelFontSize` | Number | 12 |  | Label font size |
| `xAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `xAxisLabelFontSizeRevLabels` | Bool | false |  | Reverse labels |
| `legendTitle` | String |  |  | Title text |
| `legendTitleFontSize` | Number | 16 |  | Title font size |
| `legendTitleFontFace` | List | plain | plain, bold, italic, bold-italic | Title font face |
| `legendLabelFontSize` | Number | 16 |  | Label font size |
| `legendLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Label font face |
| `legendKeyWidth` | Number | 0.6 | 0.. | Key width |
| `legendKeyHeight` | Number | 0.6 | 0.. | Key height |
| `legenPositionType` | List | outside | outside, inside, hide |  |
| `legendPosition` | List | right | top, right, bottom, left | Position |
| `legendJustification` | List | center | center, top, right, bottom, left | Justification |
| `legendPositionX` | Number | 0.8 | 0..1 | X-position |
| `legendPositionY` | Number | 0.5 | 0..1 | Y-position |
| `legendDirection` | List | vertical | horizontal, vertical | Direction |
| `groupBarType` | List | grouped | grouped, stacked | Bar type |

## `jmvbox`: Box Plot

Menu: . > Box Plot

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `var` | Variable |  | column: numeric | Variable |
| `group1` | Variable | null | column: factor | Grouping Variable 1 |
| `group2` | Variable | null | column: factor | Grouping Variable 2 |
| `flipAxes` | Bool | false |  | Flip axes |
| `naOmit` | Bool | false |  | Exclude cases listwise |
| `notch` | Bool | false |  | Notch |
| `boxWidth` | Number | 0.5 | 0..1 | Width |
| `outliers` | Bool | true |  | Show outliers |
| `title` | String |  |  | Title text |
| `titleAlign` | List | center | left, center, right | Align |
| `titleFontSize` | Number | 16 |  | Font size |
| `titleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `subtitle` | String |  |  | Title text |
| `subtitleAlign` | List | left | left, center, right | Align |
| `subtitleFontSize` | Number | 16 |  | Font size |
| `subtitleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `caption` | String |  |  | Title text |
| `captionAlign` | List | right | left, center, right | Align |
| `captionFontSize` | Number | 12 |  | Font size |
| `captionFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `xLabel` | String |  |  | Title text |
| `xLabelAlign` | List | center | left, center, right | Align |
| `xLabelFontSize` | Number | 16 |  | Font size |
| `xLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `yLabel` | String |  |  | Title text |
| `yLabelAlign` | List | center | left, center, right | Align |
| `yLabelFontSize` | Number | 16 |  | Font size |
| `yLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `titleType` | List | title | title, subtitle, caption, xTitle, yTitle |  |
| `yAxisLabelFontSize` | Number | 12 |  | Label font size |
| `yAxisRangeType` | List | auto | auto, manual | Y-Axis Range |
| `yAxisRangeMin` | Number | 0 |  | Min |
| `yAxisRangeMax` | Number | 10 |  | Max |
| `yAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `xAxisLabelFontSize` | Number | 12 |  | Label font size |
| `xAxisLabelFontSizeRevLabels` | Bool | false |  | Reverse labels |
| `xAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `legendTitle` | String |  |  | Title text |
| `legendTitleFontSize` | Number | 16 |  | Title font size |
| `legendTitleFontFace` | List | plain | plain, bold, italic, bold-italic | Title font face |
| `legendLabelFontSize` | Number | 16 |  | Label font size |
| `legendLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Label font face |
| `legendKeyWidth` | Number | 0.6 | 0.. | Key width |
| `legendKeyHeight` | Number | 0.6 | 0.. | Key height |
| `legenPositionType` | List | outside | outside, inside, hide |  |
| `legendPosition` | List | right | top, right, bottom, left | Position |
| `legendJustification` | List | center | center, top, right, bottom, left | Justification |
| `legendPositionX` | Number | 0.8 | 0..1 | X-position |
| `legendPositionY` | Number | 0.5 | 0..1 | Y-position |
| `legendDirection` | List | vertical | horizontal, vertical | Direction |

## `jmvhist`: Histogram

Menu: . > Histogram

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `var` | Variable |  | column: numeric | Variable |
| `group` | Variable | null | column: factor | Grouping Variable |
| `flipAxes` | Bool | false |  | Flip axes |
| `bins` | Bool | true |  | Show bins |
| `binWidthType` | List | auto | auto, manual | Bin Width |
| `binWidth` | Number | 0.5 | 0.. | Bin width |
| `binOpacity` | Number | 1 | 0..1 | Bin opacity |
| `line` | Bool | false |  | Show line |
| `lineSize` | Number | 0.5 |  | Line size |
| `density` | Bool | false |  | Show density |
| `densityOpacity` | Number | 0.2 | 0..1 | Density opacity |
| `densityLineSize` | Number | 0.5 |  | Line size |
| `title` | String |  |  | Title text |
| `titleAlign` | List | center | left, center, right | Align |
| `titleFontSize` | Number | 16 |  | Font size |
| `titleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `subtitle` | String |  |  | Title text |
| `subtitleAlign` | List | left | left, center, right | Align |
| `subtitleFontSize` | Number | 16 |  | Font size |
| `subtitleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `caption` | String |  |  | Title text |
| `captionAlign` | List | right | left, center, right | Align |
| `captionFontSize` | Number | 12 |  | Font size |
| `captionFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `xLabel` | String |  |  | Title text |
| `xLabelAlign` | List | center | left, center, right | Align |
| `xLabelFontSize` | Number | 16 |  | Font size |
| `xLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `yLabel` | String |  |  | Title text |
| `yLabelAlign` | List | center | left, center, right | Align |
| `yLabelFontSize` | Number | 16 |  | Font size |
| `yLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `titleType` | List | title | title, subtitle, caption, xTitle, yTitle |  |
| `yAxisLabelFontSize` | Number | 12 |  | Label font size |
| `yAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `yAxisRangeType` | List | auto | auto, manual | Y-Axis Range |
| `yAxisRangeMin` | Number | 0 |  | Min |
| `yAxisRangeMax` | Number | 10 |  | Max |
| `xAxisLabelFontSize` | Number | 12 |  | Label font size |
| `xAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `xAxisRangeType` | List | auto | auto, manual | X-Axis Range |
| `xAxisRangeMin` | Number | 0 |  | Min |
| `xAxisRangeMax` | Number | 10 |  | Max |
| `legendTitle` | String |  |  | Title text |
| `legendTitleFontSize` | Number | 16 |  | Title font size |
| `legendTitleFontFace` | List | plain | plain, bold, italic, bold-italic | Title font face |
| `legendLabelFontSize` | Number | 16 |  | Label font size |
| `legendLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Label font face |
| `legendKeyWidth` | Number | 0.6 | 0.. | Key width |
| `legendKeyHeight` | Number | 0.6 | 0.. | Key height |
| `legenPositionType` | List | outside | outside, inside, hide |  |
| `legendPosition` | List | right | top, right, bottom, left | Position |
| `legendJustification` | List | center | center, top, right, bottom, left | Justification |
| `legendPositionX` | Number | 0.8 | 0..1 | X-position |
| `legendPositionY` | Number | 0.5 | 0..1 | Y-position |
| `legendDirection` | List | vertical | horizontal, vertical | Direction |

## `scat`: Scatter Plot

Menu: . > Scatter Plot

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `x` | Variable |  | column: numeric | X-Axis |
| `y` | Variable |  | column: numeric | Y-Axis |
| `group` | Variable | null | column: factor | Grouping Variable |
| `flipAxes` | Bool | false |  | Flip axes |
| `pointSize` | Number | 2 |  | Point size |
| `regLine` | Bool | false |  | Show line |
| `lineMethod` | List | lm | lm, loess | Method |
| `lineSE` | Bool | true |  | Confidence interval |
| `title` | String |  |  | Title text |
| `titleAlign` | List | center | left, center, right | Align |
| `titleFontSize` | Number | 16 |  | Font size |
| `titleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `subtitle` | String |  |  | Title text |
| `subtitleAlign` | List | left | left, center, right | Align |
| `subtitleFontSize` | Number | 16 |  | Font size |
| `subtitleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `caption` | String |  |  | Title text |
| `captionAlign` | List | right | left, center, right | Align |
| `captionFontSize` | Number | 12 |  | Font size |
| `captionFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `xLabel` | String |  |  | Title text |
| `xLabelAlign` | List | center | left, center, right | Align |
| `xLabelFontSize` | Number | 16 |  | Font size |
| `xLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `yLabel` | String |  |  | Title text |
| `yLabelAlign` | List | center | left, center, right | Align |
| `yLabelFontSize` | Number | 16 |  | Font size |
| `yLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `titleType` | List | title | title, subtitle, caption, xTitle, yTitle |  |
| `yAxisLabelFontSize` | Number | 12 |  | Label font size |
| `yAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `yAxisRangeType` | List | auto | auto, manual | Y-Axis Range |
| `yAxisRangeMin` | Number | 0 |  | Min |
| `yAxisRangeMax` | Number | 10 |  | Max |
| `xAxisLabelFontSize` | Number | 12 |  | Label font size |
| `xAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `xAxisRangeType` | List | auto | auto, manual | X-Axis Range |
| `xAxisRangeMin` | Number | 0 |  | Min |
| `xAxisRangeMax` | Number | 10 |  | Max |
| `legendTitle` | String |  |  | Title text |
| `legendTitleFontSize` | Number | 16 |  | Title font size |
| `legendTitleFontFace` | List | plain | plain, bold, italic, bold-italic | Title font face |
| `legendLabelFontSize` | Number | 16 |  | Label font size |
| `legendLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Label font face |
| `legendKeyWidth` | Number | 0.6 | 0.. | Key width |
| `legendKeyHeight` | Number | 0.6 | 0.. | Key height |
| `legenPositionType` | List | outside | outside, inside, hide |  |
| `legendPosition` | List | right | top, right, bottom, left | Position |
| `legendJustification` | List | center | center, top, right, bottom, left | Justification |
| `legendPositionX` | Number | 0.8 | 0..1 | X-position |
| `legendPositionY` | Number | 0.5 | 0..1 | Y-position |
| `legendDirection` | List | vertical | horizontal, vertical | Direction |

## `jmvline`: Line Plot

Menu: . > Line Plot

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `mode` | List | individual | individual, aggregate | Data display |
| `x` | Variable |  |  | X-Axis |
| `y` | Variable |  | column: numeric | Y-Axis |
| `group` | Variable | null | column: factor | Grouping Variable |
| `flipAxes` | Bool | false |  | Flip axes |
| `naOmit` | Bool | false |  | Exclude cases listwise |
| `line` | Bool | true |  | Show lines |
| `lineSize` | Number | 0.5 |  | Line size |
| `point` | Bool | true |  | Show points |
| `pointSize` | Number | 2 |  | Point size |
| `aggregateType` | List | mean | mean, median | Aggregate |
| `errorBars` | List | none | none, sd, se, ci | Error bars |
| `ciWidth` | Number | 95 | 0..100 | Width |
| `errorBarWidth` | Number | 0.1 | 0.. | Error bar width |
| `errorBarSize` | Number | 0.5 | 0.. | Error bar line size |
| `title` | String |  |  | Title text |
| `titleAlign` | List | center | left, center, right | Align |
| `titleFontSize` | Number | 16 |  | Font size |
| `titleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `subtitle` | String |  |  | Title text |
| `subtitleAlign` | List | left | left, center, right | Align |
| `subtitleFontSize` | Number | 16 |  | Font size |
| `subtitleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `caption` | String |  |  | Title text |
| `captionAlign` | List | right | left, center, right | Align |
| `captionFontSize` | Number | 12 |  | Font size |
| `captionFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `xLabel` | String |  |  | Title text |
| `xLabelAlign` | List | center | left, center, right | Align |
| `xLabelFontSize` | Number | 16 |  | Font size |
| `xLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `yLabel` | String |  |  | Title text |
| `yLabelAlign` | List | center | left, center, right | Align |
| `yLabelFontSize` | Number | 16 |  | Font size |
| `yLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `titleType` | List | title | title, subtitle, caption, xTitle, yTitle |  |
| `yAxisLabelFontSize` | Number | 12 |  | Label font size |
| `yAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `yAxisRangeType` | List | auto | auto, manual | Y-Axis Range |
| `yAxisRangeMin` | Number | 0 |  | Min |
| `yAxisRangeMax` | Number | 10 |  | Max |
| `xAxisLabelFontSize` | Number | 12 |  | Label font size |
| `xAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `legendTitle` | String |  |  | Title text |
| `legendTitleFontSize` | Number | 16 |  | Title font size |
| `legendTitleFontFace` | List | plain | plain, bold, italic, bold-italic | Title font face |
| `legendLabelFontSize` | Number | 16 |  | Label font size |
| `legendLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Label font face |
| `legendKeyWidth` | Number | 1 | 0.. | Key width |
| `legendKeyHeight` | Number | 0.6 | 0.. | Key height |
| `legenPositionType` | List | outside | outside, inside, hide |  |
| `legendPosition` | List | right | top, right, bottom, left | Position |
| `legendJustification` | List | center | center, top, right, bottom, left | Justification |
| `legendPositionX` | Number | 0.8 | 0..1 | X-position |
| `legendPositionY` | Number | 0.5 | 0..1 | Y-position |
| `legendDirection` | List | vertical | horizontal, vertical | Direction |
| `groupPositionDodge` | Number | 0.5 |  | Dodge width |
| `groupColor` | Bool | true |  | Different colors |
| `groupLineType` | Bool | false |  | Different line types |
| `groupPointType` | Bool | false |  | Different point types |

## `pareto`: Pareto Plot

Menu: More > Pareto Plot

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `x` | Variable |  | column: factor | X-Axis |
| `counts` | Variable | null | column: numeric | Counts (optional) |
| `barWidth` | Number | 0.6 | 0.. | Width |
| `title` | String |  |  | Title text |
| `titleAlign` | List | center | left, center, right | Align |
| `titleFontSize` | Number | 16 |  | Font size |
| `titleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `subtitle` | String |  |  | Title text |
| `subtitleAlign` | List | left | left, center, right | Align |
| `subtitleFontSize` | Number | 16 |  | Font size |
| `subtitleFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `caption` | String |  |  | Title text |
| `captionAlign` | List | right | left, center, right | Align |
| `captionFontSize` | Number | 12 |  | Font size |
| `captionFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `xLabel` | String |  |  | Title text |
| `xLabelAlign` | List | center | left, center, right | Align |
| `xLabelFontSize` | Number | 16 |  | Font size |
| `xLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `yLabel` | String |  |  | Title text |
| `yLabelAlign` | List | center | left, center, right | Align |
| `yLabelFontSize` | Number | 16 |  | Font size |
| `yLabelFontFace` | List | plain | plain, bold, italic, bold-italic | Font face |
| `titleType` | List | title | title, subtitle, caption, xTitle, yTitle |  |
| `yAxisLabelFontSize` | Number | 12 |  | Label font size |
| `yAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
| `xAxisLabelFontSize` | Number | 12 |  | Label font size |
| `xAxisLabelRotation` | Number | 0 | 0..360 | Label rotation |
