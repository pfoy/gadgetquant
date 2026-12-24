import {remaining} from './support.mjs';
import {compareCosts,money,sample} from './ownership.mjs';

export function horizon(policy,months,today) {
  if(!Number.isInteger(months)||months<1||months>120) throw RangeError('months');
  const left=remaining(policy.through,today);
  if(left===null) return 'Unknown support end. Check release eligibility before relying on this period.';
  if(left<=0) return 'Policy month reached or passed. Check for an extension or a newer policy.';
  const margin=left-months;
  const message=margin>0?margin+' months between your target and the policy month.':
    margin===0?'Your target falls in the policy month. Exact end day unknown.':
    'Your target extends '+(-margin)+' months beyond the policy month.';
  return (policy.policySources.includes('knox')?'Provisional · ':'')+policy.through+' · '+message;
}

export function cents(raw){
  if(!/^\d{1,7}(\.\d{1,2})?$/.test(raw)) throw RangeError('amount');
  const value=Math.round(Number(raw)*100);
  if(value>100000000) throw RangeError('amount');
  return value;
}
export function repairPlan(months,fields){
  return compareCosts({...sample,months,keepFees:0,newFees:0,keepInterest:0,newInterest:0,
    keepInsurance:0,newInsurance:0,repair:cents(fields.repair),purchase:cents(fields.purchase),
    sale:cents(fields.sale),keepResale:cents(fields.keepResale),newResale:cents(fields.newResale)});
}
export function describePlan(p){
  const verdict=delta=>delta===0?'Equal cost':(delta>0?'Keep saves ':'Replace saves ')+money(Math.abs(delta));
  return [
    'Keep '+money(p.keep)+' · Replace '+money(p.replace),
    verdict(p.difference)+' over the full term.',
    p.breakEven<0?'Replacement costs less even with a free repair.':'Break-even repair total '+money(p.breakEven)+'.',
    'If resale falls 20% for the current phone alone · '+verdict(p.lowerKeep),
    'If resale falls 20% for the replacement alone · '+verdict(p.lowerNew)
  ].join('\n');
}

export function acquisition(fields){
  return cents(fields.price)+cents(fields.extras)-cents(fields.trade);
}
export function offer(fields,term,stay){
  if(![term,stay].every(n=>Number.isInteger(n)&&n>=0&&n<=120)||term===0||stay>term) throw RangeError('term');
  const base=acquisition(fields);
  const delta=cents(fields.plan)-cents(fields.credit);
  return {base,full:base+term*delta,early:base+stay*delta+(stay<term?cents(fields.exit):0),lost:(term-stay)*cents(fields.credit)};
}
