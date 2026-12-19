#include <bits/stdc++.h>
using namespace std;
const int maxn = 1000;

#define inf 0x3f3f3f3f
typedef long double lf;

int dist[maxn][maxn];
int trench[maxn][maxn];
int cable[maxn][maxn];
int n,m,p;

mt19937 rng(chrono::high_resolution_clock::now().time_since_epoch().count());

string filename = "Base_de_Dados/pmed";
//~ string filename = "caso_10";

int main(){
		
	for(int _i = 1 ; _i <= 40 ; ++_i){
	
		freopen(string(filename+std::to_string(_i)+".txt").data(),"r",stdin);
		//~ freopen(filename.data(),"r",stdin);
			cin >> n >> m >> p;
			for(int i = 1 ; i <= n ; ++i)
			for(int j = 1 ; j <= n ; ++j)
				dist[i][j] = trench[i][j] = inf;
		
			int a,b,c;
			for(int i = 0 ; i < m ; ++i){
				cin >> a >> b >> c;
				// PARECE QUE A BASE DE DADOS ESTA QUEBRADA COM MAIS DE 1 ARESTA ENTRE 2 NOS! TRATAR ISSO PEGANDO SO A PRIMEIRA E FODAC
				//~ assert(dist[a][b] == inf);
				//~ assert(dist[b][a] == inf);
				if( dist[a][b] == inf){
					dist[a][b] = dist[b][a] = c;
					trench[a][b] = trench[b][a] = c;
				}
			}
			//~ fclose(stdin);
			
			//~ freopen(string("base_formatada/pmed" + std::to_string(_i)).data(),"w",stdout);
			
			//~ // floyd Warshall algorithm
			for(int k = 1 ; k <= n ; ++k)
			for(int i = 1 ; i <= n ; ++i)
			for(int j = 1 ; j <= n ; ++j)
				if(dist[i][j] > dist[i][k] + dist[k][j]){
					dist[i][j] = dist[i][k] + dist[k][j];
				}	
				
			cout << n << '\n';
			
			// distancia entre 2 vertices
			for(int i = 1 ; i <= n ; ++i)
			for(int j = 1 ; j <= n ; ++j){
				cout << (dist[i][j] == inf ? -1 : dist[i][j])<< '\n';
				assert(dist[i][j] == dist[j][i]);
			}
			
			// custo da vala = eh o proprio custo da aresta (i) -> (j)
			for(int i = 1 ; i <= n ; ++i)
			for(int j = 1 ; j <= n ; ++j){
				cout << (trench[i][j] == inf ? -1 : trench[i][j]) << '\n';
			}
			
			
			// custo do cabo = [1,0.75 * length of the arc]  Dij
			for(int i = 1 ; i <= n ; ++i)
			for(int j = i+1 ; j <= n ; ++j){
				if(trench[i][j] != inf){
					uniform_real_distribution<lf> urd(1, 0.75 * dist[i][j]); 
					cable[j][i] = cable[i][j] = round(urd(rng));
				}
			}
			
			for(int i = 1 ; i <= n ; ++i)
			for(int j = 1 ; j <= n ; ++j){
				if(trench[i][j] == inf) cout << -1 << '\n';
				else{
					cout << cable[i][j] << '\n';
				}
				assert(cable[i][j] == cable[j][i]);
			}
			
		fclose(stdout);
	}
	
	return 0;
}
