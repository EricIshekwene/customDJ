"""Step 0: remove files fetched past a block (sites that refuse plain requests) from raw/."""
import json, os, sys
raw = sys.argv[1]
remove = {
 'photos-other/reverb-used-listing-50948952_1.jpg': 'reverb.com',
 'photos-other/reverb-used-listing-50948952_2.jpg': 'reverb.com',
 'photos-other/reverb-used-listing-50948952_3.jpg': 'reverb.com',
 'pages/reverb-fr-listing.txt': 'reverb.com',
 'photos-retailer/amazon-com_B07XJVBZ91_71vi7aUb4RL.jpg': 'amazon.com',
 'pages/amazon-com-B07XJVBZ91.txt': 'amazon.com',
 'photos-retailer/equipboard_s3-00-xl.jpg': 'equipboard.com',
 'photos-retailer/equipboard_s3-01-xl.jpg': 'equipboard.com',
 'photos-retailer/equipboard_s3-02-xl.jpg': 'equipboard.com',
 'photos-retailer/equipboard_s3-xl.webp': 'equipboard.com',
 'pages/equipboard.txt': 'equipboard.com',
 'pages/guitarcenter.txt': 'guitarcenter.com (product page)',
 'pages/mixmag-2021-controller-guide.txt': 'mixmag.net',
 'pages/serato-support-s3-lite-quickstart.txt': 'support.serato.com',
 'pages/woodbrass-fr.txt': 'woodbrass.com',
}
p = os.path.join(raw, 'sources.json')
d = json.load(open(p))
keep = [e for e in d if e.get('file') not in remove]
print('entries', len(d), '->', len(keep))
json.dump(keep, open(p, 'w'), indent=1, ensure_ascii=False)
for f in remove:
    fp = os.path.join(raw, f)
    if os.path.exists(fp):
        os.remove(fp); print('deleted', f)
    else:
        print('missing', f)
