.. _Parameters:

Parameters
==========

This section describes the individual parameter definitions.  Some parameters
are spread over multiple identifiers, to allow for multiple sources of the
information.  The best example of this is the engine data.  There is room for
two engines in this specification.  Every engine parameter is spread out over
two identifiers.  There are other times when multiple identifiers are used as
well.  There is room for multiple radios as well as multiple systems such as
fuel or electrical.

Basically anytime that it might make sense for more than one node to communicate
the same data (multiple radios or multiple engine monitors) then that data has
more than one identifier that can be used.  If there are multiple versions of
the data within a single node then that information will use the Index byte
within the data frame.  Waypoints and cylinder temperatures are common examples
of this.

This idea of using multiple identifiers and index bytes may be a bit confusing.
The reasoning lies in the CAN protocol itself.  It is an error if two different
nodes try to send a frame with the same identifier at the same time.  Because of
this if we are going to have multiple nodes trying to send the same type of
information we'd need multiple identifiers for each node.  This limits that
amount of information that we can transmit because there is a very finite number
of identifiers, so we added the idea of the indexing.

We have left room for two different engine monitoring nodes to exist on the
network and each one has a different set of identifiers for each of the engine
parameters.  There is nothing stopping the designer from having a single piece
of electronics measuring data for multiple engines.  In that case the different
identifiers can be used or the indexing.  As long as the receiving equipment
understands the distinction it doesn't matter.  Once there are multiple nodes,
then using the different identifiers becomes mandatory.  It is somewhat
confusing but it is also highly flexible.  We actually have room in this
protocol to measure 512 different exhaust gas temperatures on a single bus.  If
you need more than that you, can probably afford to run another network.

Divergence from upstream
------------------------

This copy of the specification is the billmallard fork of the MakerPlane
CAN-FIX specification.  The fork changes the contract where the project needs
it, without waiting on upstream (ORG-011).  Every such change is listed here
and in the remarks of the parameter it affects.

* **VOR/LOC Deviation (Normalized) and Glideslope Deviation (Normalized),
  482 and 483.**  New parameters.  Upstream has neither.
* **Fuel Quantity tank numbering, 550 - 553.**  Upstream names the index
  ("Aux Tank") but does not say how it combines with the identifier.  The
  fork defines it: tank *n*, counting from 1, is sent on identifier
  550 + ((*n* - 1) mod 4) with index floor((*n* - 1) / 4).  Tanks 1 - 4 stay
  on 550 - 553 at index 0, which is what existing nodes already send.
  Tanks that share an identifier must be sent by the same node, by the rule
  above.
* **Auto Pilot Commands, 268 - 269.**  Upstream defines b0 - b6.  The fork
  adds b7 - b15 (Flight Director, Yaw Damper, Level, and the Heading, Track,
  Nav, Approach, Airspeed and VNAV mode buttons) and says how a press is sent:
  one frame per press, one bit per frame, and the autopilot decides.  b0 - b6
  are unchanged.
* **Auto Pilot / FD Mode, 1240.**  Upstream names the four indexes but gives
  no values.  The fork defines them: engaged bits on index 0, the active and
  armed lateral and vertical modes on indexes 1 and 2, and the disconnect
  alert on index 255.
* **Flight Director Pitch Command and Flight Director Roll Command, 402 and
  403, and Selected Heading, 484.**  New parameters.  Upstream has none of
  them.
* **Transponder Commands, 274 - 275.**  Upstream defines b0 - b5.  The fork
  adds b6 (ON) and b7 (GND) and says how a press is sent: one frame per
  press, one bit per frame, each mode bit an absolute selection, and the
  transponder decides.  b0 - b5 are unchanged.
* **Transponder Code, 1236.**  Upstream gives the type and no remarks.  The
  fork defines the digit order (thousands first), the 0 - 7 range, and how
  often the transponder sends it.
* **Transponder Code Request, 308 - 309, Transponder Status, 1237,
  Transponder Flight ID, 1238, and Transponder Reported Altitude, 1239.**
  New parameters.  Upstream has none of them.

.. include:: parameter_list.rst
