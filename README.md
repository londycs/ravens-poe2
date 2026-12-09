# Baltimore Ravens · Path of Exile 2
A fan-made purple, black and gold edition of [NeverSink Regular](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2). Label brightness follows the original styling. Visibility, map icons, beams and sounds come from upstream.

## Install
Download the raw Baltimore-Ravens.filter file. In PoE2, open Options → Game and click the folder beside Item Filter. Copy the file there, refresh the filter list and select Baltimore-Ravens. Replace your local copy after each update.

## Update or customize
In GitHub, choose Actions → Update Ravens filter → Run workflow. The workflow also checks upstream every Monday and commits changed output. To tune the colors, edit PALETTE in build.py and run the workflow again. For a local build, run python3 build.py with internet access.
