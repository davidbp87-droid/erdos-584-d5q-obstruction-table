#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// D(5,q), q prime. Vertex id: side*q^5 + base-q digits (x0,x1,x3,x4,x5)
int q,Q5;
void decode(int id,int side,int*x){int v=id-side*Q5;for(int i=4;i>=0;i--){x[i]=v%q;v/=q;}}
int encode(int side,int*x){int v=0;for(int i=0;i<5;i++)v=v*q+x[i];return side*Q5+v;}
int neigh(int id,int t){ // t=0..q-1 choice of l0 (point side) or p0 (line side)
 int side=id>=Q5; int x[5]; decode(id,side,x); int y[5];
 if(!side){int p0=x[0],p1=x[1],p3=x[2],p4=x[3],p5=x[4];int l0=t;
   y[0]=l0; y[1]=(p1+p0*l0)%q; y[2]=(p3+p0*y[1])%q; y[3]=(p4+l0*p1)%q; y[4]=(p5+l0*p3)%q;
   return encode(1,y);
 } else {int l0=x[0],l1=x[1],l3=x[2],l4=x[3],l5=x[4];int p0=t;
   // l1=p1+p0*l0 => p1=l1-p0*l0; l3=p3+p0*l1 => p3=l3-p0*l1; p4=l4-l0*p1; p5=l5-l0*p3
   y[0]=p0; y[1]=((l1-p0*l0)%q+q)%q; y[2]=((l3-p0*l1)%q+q)%q; y[3]=((l4-l0*y[1])%q+q)%q; y[4]=((l5-l0*y[2])%q+q)%q;
   return encode(0,y);
 }
}
int main(int argc,char**argv){
 q=atoi(argv[1]); Q5=q*q*q*q*q; int n=2*Q5;
 // verify adjacency symmetric + degree
 long long e=0;
 for(int id=0;id<n;id++) for(int t=0;t<q;t++){int v=neigh(id,t); e++;
   int ok=0; for(int s=0;s<q;s++) if(neigh(v,s)==id) ok=1;
   if(!ok){printf("ASYMMETRIC %d %d\n",id,v);return 1;} }
 e/=2;
 // components
 char*seen=calloc(n,1); int*stack=malloc(n*sizeof(int)); int ncomp=0,maxcomp=0;
 for(int s=0;s<n;s++) if(!seen[s]){ncomp++;int sp=0,c=0;stack[sp++]=s;seen[s]=1;
   while(sp){int u=stack[--sp];c++;for(int t=0;t<q;t++){int v=neigh(u,t);if(!seen[v]){seen[v]=1;stack[sp++]=v;}}}
   if(c>maxcomp)maxcomp=c;}
 // no cycle <=8: BFS depth<=4 from each vertex
 int*dist=malloc(n*sizeof(int)); int*parent=malloc(n*sizeof(int)); int*queue=malloc(n*sizeof(int));
 int*stamp=calloc(n,sizeof(int)); int curstamp=0; int shortest=999;
 for(int s=0;s<n;s++){
   curstamp++; int qh=0,qt=0; queue[qt++]=s; stamp[s]=curstamp; dist[s]=0; parent[s]=-1;
   while(qh<qt){int u=queue[qh++]; if(dist[u]>=4) continue;
     for(int t=0;t<q;t++){int v=neigh(u,t);
       if(stamp[v]!=curstamp){stamp[v]=curstamp;dist[v]=dist[u]+1;parent[v]=u;queue[qt++]=v;}
       else if(v!=parent[u]&&u!=parent[v]){int cyc=dist[u]+dist[v]+1; if(cyc<shortest)shortest=cyc;}
     }}
   if(shortest<=8) break;
 }
 printf("q=%d n=%d e=%lld degree=%d components=%d maxcomp=%d shortest_cycle_le8_found=%d delta2n2=%.4f\n",q,n,e,q,ncomp,maxcomp,shortest,q*q/4.0);
 return 0;
}
