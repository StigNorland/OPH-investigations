# What should stay fixed in a Spindle stationarity test?

Hi Bernhard,

I’ve collected our [OPH investigations and related controls](https://github.com/StigNorland/OPH-investigations/tree/1b4acede33b34527b2a3ab08bbf78f1b4af7749d/experiments) in one place. After reading the [finite-screen audit](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/code/finite_screen_audit/README.md#L13-L37), I wanted to check whether fixing the **total load of the entire screen** would restore stationarity.

We took the four-home example from the audit and conditioned the opening distribution on exactly 20 units across 20 homes. Moving a small amount of probability from `1111` to `0211` still gives a first derivative of **2 ln 5** for entropy plus openness. Both records leave 16 units for the other 16 homes, so the outside factors cancel and the probability ratio stays 25 to 1.

What caught my attention is that the first pair has even load in both cases. The fair gate’s reversal probability on that seam stays unchanged while the regional entropy changes. Other seams can still distinguish the records.

The open question is whether Spindle permits this variation in both directions at fixed **proper volume**. Counting four homes alone doesn’t establish that.

**Which two preparations would you compare, and how would you check that their proper volumes agree independently of the entropy calculation?** I’d like to use that comparison to test the area response and, if possible, read an off-centre clock on the same events.

[Exact arithmetic checks](https://github.com/StigNorland/OPH-investigations/blob/1b4acede33b34527b2a3ab08bbf78f1b4af7749d/tests/test_oph_audit.py) · [Full audit and limitations](https://github.com/StigNorland/OPH-investigations/blob/1b4acede33b34527b2a3ab08bbf78f1b4af7749d/docs/OPH-AUDIT.md)

Stig
