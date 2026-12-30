// A proposal is not a change. Only an explicit confirmation can update the form.
function propose(raw) {
  const phrase = raw.normalize('NFC').toLowerCase().replace(/[.,!?।]/g,' ')
    .trim().replace(/\s+/g,' ');
  if (/^(bakery nayi hai naya udyam chahiye|बेकरी नई है नया उद्यम चाहिए)$/.test(phrase))
    return {question:'Does this enterprise already have Udyam? Check registration history first.'};
  const rules = [
    ['status','New', /^(naya business|नया बिजनेस|नया बिज़नेस)( hai| है)?$|^new business$/u],
    ['status','Existing Udyam', /^(existing udyam|already registered|pehle se registered hai|पहले से रजिस्टर्ड है)$/],
    ['status','Legacy', /^legacy registration$/],
    ['pan','No', /^(pan|पैन) (nahi|nahin|नहीं|नही)( hai| है)?$|^no pan$/],
    ['pan','Yes', /^(pan hai|पैन है|i have pan|nahi pan hai|नहीं पैन है)$/],
    ['aadhaar','Yes', /^(aadhaar hai|aadhar hai|आधार है)$/],
    ['aadhaar','No', /^(aadhaar nahi hai|aadhar nahi hai|आधार नहीं है)$/]
  ];
  const hit = rules.find(r=>r[2].test(phrase));
  return hit ? {field:hit[0],value:hit[1]} : null;
}
if (typeof module !== 'undefined') module.exports = propose;
