function lg(x){const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,.1208650973866179e-2,-.5395239384953e-5];let y=x,t=x+5.5;t-=(x+.5)*Math.log(t);let s=1.000000000190015;for(const v of c)s+=v/++y;return -t+Math.log(2.5066282746310005*s/x)}
function cf(x,a,b){let qab=a+b,qap=a+1,qam=a-1,c=1,d=1-qab*x/qap;if(Math.abs(d)<1e-30)d=1e-30;d=1/d;let h=d;for(let m=1;m<=300;m++){let m2=2*m,aa=m*(b-m)*x/((qam+m2)*(a+m2));d=1+aa*d;if(Math.abs(d)<1e-30)d=1e-30;c=1+aa/c;if(Math.abs(c)<1e-30)c=1e-30;d=1/d;h*=d*c;aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));d=1+aa*d;if(Math.abs(d)<1e-30)d=1e-30;c=1+aa/c;if(Math.abs(c)<1e-30)c=1e-30;d=1/d;const del=d*c;h*=del;if(Math.abs(del-1)<3e-12)break}return h}
function ib(x,a,b){if(x<=0)return 0;if(x>=1)return 1;const bt=Math.exp(lg(a+b)-lg(a)-lg(b)+a*Math.log(x)+b*Math.log(1-x));return x<(a+1)/(a+b+2)?bt*cf(x,a,b)/a:1-bt*cf(1-x,b,a)/b}
function fcdf(f,d1,d2){return ib(d1*f/(d1*f+d2),d1/2,d2/2)}
function fcrit(al,d1,d2){let lo=0,hi=1;while(1-fcdf(hi,d1,d2)>al)hi*=2;for(let i=0;i<100;i++){const m=(lo+hi)/2;(1-fcdf(m,d1,d2)>al)?lo=m:hi=m}return (lo+hi)/2}
function ncfcdf(f,d1,d2,lam){const x=d1*f/(d1*f+d2),h=lam/2;let s=0;const J=Math.max(200,Math.ceil(h+12*Math.sqrt(h+1)));for(let j=0;j<=J;j++){const p=Math.exp(-h+j*Math.log(h||1e-300)-lg(j+1));s+=p*ib(x,d1/2+j,d2/2)}return s}
function power(n,k,f2,al){const d2=n-k-1;if(d2<1)return 0;return 1-ncfcdf(fcrit(al,k,d2),k,d2,f2*n)}
function nmin(k,f2,al,pw){for(let n=k+2;n<20000;n++)if(power(n,k,f2,al)>=pw)return n}
module.exports={nmin,power};
