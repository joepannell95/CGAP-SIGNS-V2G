import sys, json, os, csv
sys.path.insert(0,'/home/claude/a27/gen')
import render
from PIL import Image
HS='MAY BE HIDDEN BY SNOW'
# header, l1, l2, l3, title subject, for, sector tag, industry, why, where, who, extra keywords, amazon?
R=[
('WARNING','BED RAIL ENTRAPMENT HAZARD','CHECK MATTRESS FIT AND STRAPS','BEFORE EACH PATIENT USE','Bed Rail Entrapment Hazard','Nursing Homes and Hospitals','Nursing Home','Hospitals and Healthcare',
 'A gap between a bed rail and the mattress can trap a person. This sign puts the fit and strap check in front of staff before the bed goes back into use.','In bed assembly and equipment prep areas, storage rooms and repair shops where rails go on beds.','Nursing home and assisted living managers, hospital equipment techs and medical equipment rental shops.','bed safety rail assisted living medical equipment rental caregiver',1),
('WARNING','LEAD CONTAMINATED GOODS','RECALLED PRODUCTS ONLY','DO NOT RETURN TO STOCK','Lead Contaminated Goods Hold Area','Warehouses and Returns Centers','Warehouse','Warehouses and Logistics',
 'Recalled goods that go back on the shelf get shipped again. This sign marks the hold area so nobody mixes them with sellable stock.','At the hold cage, shelf or floor area set aside for recalled items.','Warehouse managers, returns centers, retailers and distributors.','recall quarantine hold area returns inventory lead paint toys',1),
('WARNING','PROPANE TANK',HS,'KEEP EQUIPMENT CLEAR','Propane Tank Hidden by Snow','Farms and Commercial Properties','Farm','Agriculture and Farms',
 'Drifted snow can bury a propane tank, and a loader bucket or plow can tear it open. This sign marks the spot before the snow does the hiding.','On a post next to the tank, high enough to stay above the deepest snow you get.','Farm owners, propane dealers, property managers and snow removal contractors.','propane snow plow marker buried tank loader',0),
('WARNING','LP-GAS TANK',HS,'KEEP EQUIPMENT CLEAR','LP-Gas Tank Hidden by Snow','Farms and Commercial Properties','Farm','Agriculture and Farms',
 'Drifted snow can bury an LP-gas tank, and a loader bucket or plow can tear it open. This sign marks the spot before the snow does the hiding.','On a post next to the tank, high enough to stay above the deepest snow you get.','Farm owners, gas dealers, property managers and snow removal contractors.','lp gas tank snow plow marker buried tank loader farm',1),
('DANGER','ROOF SKYLIGHT',HS,'DO NOT STEP HERE','Roof Skylight Hidden by Snow','Roofing Crews and Facility Maintenance','Roofing Crew','Construction and Trades',
 'A skylight under snow looks like the rest of the roof and will not hold a person. This sign marks each one so crews know where not to walk.','On a raised stand or post at each skylight. It works alongside covers, guardrails and fall protection, not in place of them.','Roofing contractors, warehouse managers and building maintenance crews.','skylight fall hazard snow removal roof marker',1),
('WARNING','SNOWMAKING ACCESS','STEEP ICY TERRAIN','USE MARKED ROUTES ONLY','Snowmaking Access Steep Icy Terrain','Ski Resorts','Ski Resort','Recreation Sports and Entertainment',
 'Snowmakers work at night on steep ice. This sign keeps the crew on the route you picked instead of the short way down.','Where the crew leaves the road or trail to reach guns, hydrants and pump houses.','Snowmaking managers, mountain operations and lift maintenance leads.','ski area snowmaker trail route ice slope crew',1),
('WARNING','LOADING DOCK EDGE',HS,'STAY BACK FROM EDGE','Loading Dock Edge Hidden by Snow','Warehouses','Warehouse','Warehouses and Logistics',
 'Blown snow can fill in beside a dock until the edge disappears. This sign shows people on foot and on equipment where the drop is.','On the dock wall or a post at each open edge, above plow height.','Warehouse managers, shipping leads and snow removal contractors.','dock edge fall hazard snow forklift warehouse winter',1),
('WARNING','DRAINAGE DITCH',HS,'KEEP VEHICLES CLEAR','Drainage Ditch Hidden by Snow','Public Works and Property Managers','Public Works','Government and Public Safety',
 'A ditch full of snow looks like flat ground. This sign keeps plows, trucks and visitors out of it.','On posts along the ditch line, especially at lot edges, turns and driveways.','Public works departments, property managers and plow contractors.','ditch snow plow marker roadside culvert lot edge',1),
('CAUTION','EQUIPMENT ANCHORS',HS,'WATCH YOUR STEP','Equipment Anchors Hidden by Snow','Industrial Yards','Industrial Yard','Manufacturing and Industrial',
 'Anchor bolts and tie-downs stick up just enough to trip a person, and snow covers them first. This sign warns people before they walk through.','At the corners of the pad or yard where anchors, bolts or tie-downs stay in the ground.','Plant managers, rental yards and site safety coordinators.','anchor bolts trip hazard snow yard pad tie down',1),
('CAUTION','IRRIGATION VALVES',HS,'KEEP PLOWS CLEAR','Irrigation Valves Hidden by Snow','Farms and Golf Courses','Farm','Agriculture and Farms',
 'One pass with a plow can snap a valve nobody can see, and you will not find out until spring. This sign marks where they are.','On a post beside each valve box or riser near a road, lot or field entrance.','Farm managers, golf course superintendents and grounds crews.','irrigation valve box riser snow plow marker grounds',1),
('WARNING','WARMING SHELTER','STOVE FIRE HAZARD','KEEP FUEL AND CLOTHING BACK','Warming Shelter Stove Fire Hazard','Logging Crews','Logging Crew','Construction and Trades',
 'Wet gloves, chain oil and a hot stove in one small shack is how fires start. This sign keeps the space around the stove open.','On the wall next to the stove or heater, at eye level.','Logging contractors, winter construction crews and camp managers.','logging warming shack stove heater fire winter crew',1),
('WARNING','WARMING SHELTER','CARBON MONOXIDE HAZARD','KEEP VENTS OPEN','Warming Shelter Carbon Monoxide Hazard','Logging and Construction Crews','Logging Crew','Construction and Trades',
 'People close the vents to hold heat, and a heater can fill a small shelter with carbon monoxide. This sign reminds the crew to leave them open.','Inside the door and next to each vent.','Logging contractors, winter construction crews and camp managers.','carbon monoxide heater warming shack tent vent winter crew',1),
('WARNING','ACCESS LADDER','ICE ON RUNGS','DO NOT CLIMB UNTIL CLEARED','Access Ladder Ice on Rungs','Industrial Maintenance Crews','Industrial Maintenance','Manufacturing and Industrial',
 'Ice on a fixed ladder is hard to see from the ground. This sign stops the climb until somebody checks and clears the rungs.','At the bottom of fixed ladders on tanks, silos, roofs and towers.','Maintenance leads, plant managers and facility crews.','fixed ladder icy rungs frozen tank silo roof winter',1),
('WARNING','RETAINING WALL EDGE',HS,'STAY BACK FROM EDGE','Retaining Wall Edge Hidden by Snow','Property Managers','Commercial Property','Offices and Commercial Property',
 'Snow piled against the top of a wall hides the drop. This sign keeps people and plows back from it.','On posts along the top of the wall, set back from the edge.','Property managers, schools, apartment complexes and plow contractors.','retaining wall fall hazard snow plow lot edge',1),
('NOTICE','WINTER CHECK-IN STATION','SIGN OUT BEFORE YOU GO','SIGN IN WHEN YOU RETURN','Winter Check-In Station','Utility and Field Crews','Utility Crew','Energy Utilities and Telecom',
 'When somebody works alone in the cold, the office has to know if they did not come back. This sign marks the spot where that gets tracked.','At the yard office, dispatch window or crew trailer next to the sign-out board.','Utility supervisors, line crews, public works and field service managers.','lone worker sign out board cold weather field crew dispatch',1),
('WARNING','PAD-MOUNT TRANSFORMER',HS,'KEEP PLOWS CLEAR','Pad-Mount Transformer Hidden by Snow','Electric Utilities and Property Managers','Electric Utility','Energy Utilities and Telecom',
 'A plow that hits a buried transformer can put live parts in the open and the lights out for the block. This sign marks it before the snow piles up.','On a post beside the transformer, clear of the doors, tall enough to show above the snow.','Electric utilities, co-ops, apartment managers and plow contractors.','transformer pad mount snow plow marker electric utility',1),
('CAUTION','FIRE HYDRANT',HS,'DO NOT PILE SNOW HERE','Fire Hydrant Hidden by Snow','Fire Departments and Property Managers','Fire Department','Government and Public Safety',
 'Crews lose time digging for a hydrant nobody can find. This sign marks it and tells plow drivers to put the pile somewhere else.','On a post right behind the hydrant, facing the road.','Fire departments, water utilities, HOAs and property managers.','hydrant marker snow pile fire department water utility',1),
('CAUTION','STORM DRAIN',HS,'DO NOT PILE SNOW HERE','Storm Drain Hidden by Snow','Public Works and Parking Lots','Public Works','Government and Public Safety',
 'A drain under a snow pile cannot take the melt, and the lot floods and freezes. This sign keeps piles off it.','On a post or fence next to the drain.','Public works departments, property managers and plow contractors.','storm drain catch basin snow pile parking lot flooding',1),
('CAUTION','SEPTIC TANK LID',HS,'DO NOT DRIVE HERE','Septic Tank Lid Hidden by Snow','Campgrounds and Rural Properties','Campground','Parks Camping and Outdoors',
 'A septic lid is not made to carry a truck or plow. This sign keeps wheels off it when nobody can see it.','On posts at the edge of the tank area, where a vehicle would drive in.','Campground owners, rural schools, septic companies and property managers.','septic lid drain field snow plow vehicle marker',1),
('WARNING','POND EDGE',HS,'STAY BACK','Pond Edge Hidden by Snow','HOAs and Property Managers','HOA','Apartments and Residential',
 'Snow makes a pond and its bank look like a field. This sign tells people where solid ground stops.','On posts around the bank, most of all near paths, lots and sledding hills.','HOAs, apartment managers, parks and golf courses.','pond bank ice snow retention pond marker sledding',1),
('CAUTION','CURB AND ISLAND',HS,'PLOW WITH CARE','Curb and Island Hidden by Snow','Parking Lots','Parking Lot','Parking Signs',
 'A plow that catches a curb breaks the curb, the plow or both. This sign shows drivers where the islands are.','At the ends of parking islands and along curbs that stick out into the lane.','Property managers, retail centers and plow contractors.','parking island curb marker snow plow lot damage',1),
('CAUTION','SPEED BUMP',HS,'RAISE PLOW BLADE','Speed Bump Hidden by Snow','Parking Lots and Apartments','Parking Lot','Parking Signs',
 'Plows tear up speed bumps the driver never saw. This sign gives them time to lift the blade.','On both sides of the road, a few yards ahead of each bump.','Apartment managers, schools, HOAs and plow contractors.','speed bump hump marker snow plow blade apartment',1),
('WARNING','GUY WIRES',HS,'KEEP VEHICLES CLEAR','Guy Wires Hidden by Snow','Telecom and Utility Sites','Telecom Site','Energy Utilities and Telecom',
 'A guy wire in blowing snow is close to invisible, and hitting one can bring down what it holds up. This sign marks the anchor end.','At each guy anchor, facing the way vehicles and sleds come from.','Tower companies, utilities, radio stations and farm owners.','guy wire anchor tower snow snowmobile plow utility',1),
('CAUTION','STAIR STEPS',HS,'USE HANDRAIL','Stair Steps Hidden by Snow','Commercial Buildings','Commercial Building','Offices and Commercial Property',
 'Packed snow can turn steps into a ramp. This sign tells people there are steps and to hold on.','At the top and bottom of outdoor stairs.','Building managers, schools, churches and apartment complexes.','outdoor stairs steps snow slip fall handrail entrance',1),
('CAUTION','WELL CAP',HS,'KEEP PLOWS CLEAR','Well Cap Hidden by Snow','Farms and Rural Properties','Farm','Agriculture and Farms',
 'Break a well cap with a plow and you can lose the water supply. This sign marks it so drivers go around.','On a post beside the well, tall enough to show above the snow.','Farm owners, campgrounds, rural schools and well drillers.','well head casing water well snow plow marker rural',1),
('WARNING','CULVERT END',HS,'KEEP VEHICLES CLEAR','Culvert End Hidden by Snow','Road Crews and Public Works','Road Crew','Government and Public Safety',
 'The end of a culvert is a drop-off and a pipe edge, and snow covers both. This sign keeps wheels and blades away from it.','On a post at each end of the culvert, facing traffic.','Public works departments, road crews, farms and plow contractors.','culvert marker driveway ditch road snow plow',1),
('CAUTION','CATTLE GUARD',HS,'CROSS SLOWLY','Cattle Guard Hidden by Snow','Cattle Ranches','Cattle Ranch','Agriculture and Farms',
 'Hit a cattle guard at speed with a plow down and something breaks. This sign gives drivers time to slow down and lift.','On both sides of the road, ahead of the cattle guard.','Ranchers, road departments and oilfield lease roads.','cattle guard ranch gate road snow plow crossing',1),
('DANGER','ROOF EDGE',HS,'STAY BACK','Roof Edge Hidden by Snow','Roofing Crews and Facility Maintenance','Roofing Crew','Construction and Trades',
 'Snow can hang past the edge of a roof and look solid. This sign shows crews where the roof stops.','On raised stands set back from the edge. It works alongside guardrails and fall protection, not in place of them.','Roofing contractors, school districts and building maintenance crews.','roof edge snow removal fall hazard overhang shoveling',1),
('CAUTION','FUEL FILL PIPE',HS,'KEEP PLOWS CLEAR','Fuel Fill Pipe Hidden by Snow','Fleet Yards and Commercial Buildings','Fleet Yard','Automotive and Fleet',
 'A plow can shear off a fill pipe and leave you with a fuel spill. This sign marks it.','On the wall or a post beside the fill pipe.','Fleet managers, schools, building owners and heating oil dealers.','fuel oil fill pipe tank snow plow marker fleet yard',1),
('CAUTION','UTILITY VAULT LID',HS,'KEEP PLOWS CLEAR','Utility Vault Lid Hidden by Snow','Utilities and Telecom Sites','Utility','Energy Utilities and Telecom',
 'A plow blade can pop a vault lid and leave an open hole under the snow. This sign marks the lid so the blade goes up.','On a post beside the vault, facing the way plows come from.','Utilities, telecom carriers, campuses and plow contractors.','utility vault handhole manhole lid snow plow marker',1),
('CAUTION','PARKING BLOCKS',HS,'WATCH YOUR STEP','Parking Blocks Hidden by Snow','Parking Lots','Parking Lot','Parking Signs',
 'A parking block under snow trips people and catches plows. This sign warns both.','At the front of the row, where people walk from their cars.','Property managers, retail centers, churches and schools.','wheel stop parking bumper trip hazard snow lot',1),
('DANGER','MANURE PIT EDGE',HS,'KEEP OUT','Manure Pit Edge Hidden by Snow','Dairy and Livestock Farms','Dairy Farm','Agriculture and Farms',
 'Snow over a crusted pit looks like solid ground. This sign keeps people, animals and equipment off it.','On the fence and at every gate around the pit.','Dairy and hog farm owners, herd managers and custom haulers.','manure lagoon pit dairy hog farm snow crust fence',1),
('WARNING','RAIL SPUR TRACK',HS,'STOP AND LOOK BOTH WAYS','Rail Spur Track Hidden by Snow','Rail Served Plants and Yards','Rail Yard','Marine Aviation and Transit',
 'Snow covers the rails and deadens the sound of a moving car. This sign tells drivers and people on foot that a track is there.','On both sides of every place a road or path crosses the spur.','Plant managers, grain elevators, rail yards and industrial parks.','rail spur crossing track snow railcar plant yard',1),
('CAUTION','LOW BOLLARDS',HS,'PLOW WITH CARE','Low Bollards Hidden by Snow','Commercial Buildings','Commercial Building','Offices and Commercial Property',
 'Short bollards disappear in one good snow. This sign shows plow drivers where the row is.','On the wall behind the bollards or on a post at each end of the row.','Property managers, retail centers, utilities and plow contractors.','bollard marker snow plow damage storefront gas pump',1),
]
rows=[]; n0=117291
for i,r in enumerate(R):
    h,l1,l2,l3,subj,sec,tag,ind,why,where,who,kw,az=r
    rows.append(dict(sku=f'CGAP-A{n0+i:06d}-812',h=h,l1=l1,l2=l2,l3=l3,subj=subj,sec=sec,tag=tag,ind=ind,why=why,where=where,who=who,kw=kw,az=az))
json.dump(rows,open('rows.json','w'),indent=0)
os.makedirs('img',exist_ok=True)
for r in rows:
    f=r['sku'].lower(); im=render.sign(r['h'],[r['l1'],r['l2'],r['l3']]); render.save_png(im,f'img/{f}.png',r['h'])
    render.spec(im).quantize(colors=32,method=2,dither=0).save(f'img/{f}-spec.png',compress_level=7)
c=Image.new('RGB',(6*300,6*206),'gray')
for i,r in enumerate(rows): c.paste(Image.open(f"img/{r['sku'].lower()}.png").convert('RGB').resize((296,197)),((i%6)*300+2,(i//6)*206+2))
c.save('sheet.jpg'); print(len(rows), rows[-1]['sku'])
