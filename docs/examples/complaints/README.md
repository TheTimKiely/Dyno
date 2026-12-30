# What does one resolved complaint cost?

Open `flow.html` locally. Select `F1` and follow its inputs to the four sources. The records and code illustrate one reporting period and one eligible cohort. This is a design example, independent of any live Sunstone implementation.

The example uses 6,000 paid handling minutes at $30 per hour. Add $90 in attributable AI charges to $3,000 in labor and divide by 300 distinct resolutions. The result is **$10.30 per resolution**. It covers only the two stated cost categories. A lower rate could reflect case mix or higher volume. It does not establish savings or explain the effect of AI.

From the extracted kit directory run `python -B examples/complaints/cost.py`. Inspect `planned.json` alongside the example and the tests. The command name in the sample is `complaint-cost`. The tests check the value and reject a zero denominator. They use the same trace helper as the [disposable exercise](../../practice.md). This example is outside the installed overlay. It produces no approval.

Try changing the order of inputs to the calculation of `T2`. Addition still yields the same number. A guarded check requires agreement on the input order as well. To see the check in action, use the disposable exercise or run the included test suite. Use actual paths and registered commands for real projects.
