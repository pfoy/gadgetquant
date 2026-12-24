const guides={
  Apple:'https://support.apple.com/en-us/102574',
  Google:'https://support.google.com/pixelphone/answer/7106961?hl=en',
  Samsung:'https://www.samsung.com/us/support/answer/ANS10001612/'
};
const lightning=new Set(['gq-0001','gq-0006','gq-0007','gq-0008']);
export function charging(d){
  if(!lightning.has(d.id)&&!['gq-0002','gq-0003','gq-0004','gq-0005'].includes(d.id)) throw Error('Review port');
  return {port:lightning.has(d.id)?'Lightning':'USB-C',guide:guides[d.maker],maker:d.maker};
}
export function fit({port},socket,cable){
  const [adapterEnd,phoneEnd]=cable.split('/');
  const errors=[];
  if(socket!==adapterEnd) errors.push('Adapter end needs '+socket+'.');
  if(port!==phoneEnd) errors.push('Phone end needs '+port+'.');
  return errors.join(' ');
}
export function checkKit(profile,socket,cable,mode){
  const issue=fit(profile,socket,cable);
  if(issue) return issue;
  const match='Both ends fit. ';
  if(socket==='USB-C'){
    if(profile.maker==='Apple'&&mode==='pd') return match+'20W USB Power Delivery is a wired fast-charge option.';
    if(profile.maker==='Google'&&['pd','pps'].includes(mode)) return match+'This adapter meets a Google charging recommendation.';
  }
  return match+'Charging speed unverified. Check the manufacturer guide for adapter requirements.';
}
