#include <bits/stdc++.h>
using namespace std;

#define inf  0x3f3f3f3f
#define infl 0x3f3f3f3f3f3f3f3f
#define eps 1e-10
#define pb push_back

typedef pair<int,int> ii;
typedef long double lf;
typedef pair<int,lf> id;
typedef vector<int> vi;
typedef pair<ii,lf> iid;
typedef vector<iid> viid;
typedef vector<ii> vii;

const int maxn = 22;
const int root = 20;

#define TRIN 40
#define CABLE 6

const int p = 1;


lf dist[maxn][maxn],custo_cabo[maxn][maxn],custo_trincheira[maxn][maxn],radius;
int n,x[maxn],y[maxn];

vii edges;
vi g[maxn];
bool valid;
int vis[maxn];

lf ANS;
vi h[maxn],config;



lf dfs(int u,int pai, lf cabo, vi &servers){
	if(!valid) return 0;
	vis[u] = 1;
	lf ret = 0;
	for(auto v : g[u]){
		if(vis[v] == 0){
			ret += custo_trincheira[u][v] + dfs(v,u,cabo + custo_cabo[u][v],servers);
			if(servers[v] == 2){
				ret += cabo + custo_cabo[u][v];
			}
		}
		if(vis[v] == 1 && v != pai){
			valid = 0;
		}
	}
	vis[u] = 2;
	return ret;
}


void build_graph(int idx, vi & servers){
	if(idx == (int) edges.size()){		
		// tem que ser uma arvore.: uma componente conexa que nao tem ciclo.
		
		//~ cout << "ASDASDASDASDA\n";
		
		valid = true;
		int pp = 0;
		for(int i = 0 ; i < (int) servers.size() ; ++i){
			vis[i] = 0;
			if(servers[i] == 1)	pp = i;
		}
		//~ cout << pp << '\n';
		lf ans = dfs(pp,pp,0,servers);
		if(!valid) return;
		for(int i = 0 ; i < (int) servers.size() ; ++i){
			if(vis[i] == 0 && servers[i] > 1) return;
			ans += (servers[i] == 2) * 100;
		}
		
		//~ cout << "ASDS" << '\n';
		if(ANS > ans){
			ANS = ans;
			config = servers;
			for(int i = 0 ; i < maxn ; ++i) h[i] = g[i];
		}
		
		return;
	}
	
	int u = edges[idx].first;
	int v = edges[idx].second;
	
	build_graph(idx+1, servers);
	g[u].push_back(v);
	g[v].push_back(u);
	build_graph(idx+1, servers);
	g[u].pop_back();
	g[v].pop_back();
}		



bool check(vi servers){
	// separa servidores
	vi sp,ss,resto;
	for(int i = 0 ; i < n; ++i){
		if(servers[i] == 1) sp.push_back(i);
		else if(servers[i] == 2) ss.push_back(i);
		else resto.push_back(i);
	}
	
	// verifica se a solução é boa
	for(int i : resto){
		bool okay = false;
		for(int j : sp){
			if(radius > dist[i][j] + eps){
				okay = true;
				break;
			}
		}
		if(okay == false){
			for(int j : ss){
				if(radius > dist[i][j] + eps){
					okay = true;
					break;
				}
			}		
		}
		if(okay == false)
			return false;
	}
	return true;
	// a solução é valida.
}

void solve(vi & servers){
	if(!check(servers)) return;
	build_graph(0,servers);
}


void brute(){
	//~ for(int k = 0 ; k <= n-p-4 ; ++k){ // quantidade de servidor secundario 
		int k = 5;
		vi servers(n);
		for(int i = 0 ; i < p ; ++i) 	 servers[i] = 1;
		for(int j = p ; j < p+k ; ++j) servers[j] = 2;
		sort(servers.begin(),servers.end());
		
		for(auto i : servers){
			cout << i;
		}
		cout << '\n';
		
		do{	
			solve(servers);
		}while(next_permutation(servers.begin(),servers.end()));
		
	//~ }
}


int main(){
	
	cin >> radius;
	
	double begin = clock();
	ANS = inf;

	freopen("caso_de_test","r",stdin);
	
	cin >> n;
	
	for(int i = 0 ; i < n ; ++i){
		cin >> x[i] >> y[i];		
	}
	
	for(int i = 0 ; i < n ; ++i){
		for(int j = 0 ; j < n ; ++j){
			cin >> custo_cabo[i][j];
		}
	}
	
	
	for(int i = 0 ; i < n ; ++i){
		for(int j = 0 ; j < n ; ++j){
			cin >> custo_trincheira[i][j];
		}
	}
	
	
	for(int i = 0 ; i < n; ++i){
		for(int j = i+1 ; j < n ; ++j){
			edges.pb({i,j});
		}
	}
	
	// calculo das distancias
	for(int i = 0 ; i < n ; ++i)
	for(int j = i ; j < n ; ++j)
		dist[i][j] = dist[j][i] = hypot(x[i]-x[j],y[i]-y[j]);

			
	brute();

	cout << "Best solution: " << ANS << '\n';
	cout << "Configuration: ";
	for(int i = 0 ; i < n ; ++i)
		cout << config[i] << " \n"[i == n-1];
	cerr << "time: " << (((double)clock()-begin)/CLOCKS_PER_SEC) << '\n';
	
	//~ exit(0);
	
	set<ii> st;
	for(int i = 0 ; i < maxn ; ++i){
		for(auto v : h[i]){
			st.insert({min(i,v),max(i,v)});
		}
	}
	
	freopen("plot_graphic","w",stdout);
	cout << n << '\n';
	cout << radius << '\n';
	for(int i = 0 ; i < n ; ++i){
		cout << x[i] << " " << y[i] << " " << config[i] << '\n';
	}
	cout << st.size() << '\n';
	for(auto [u,v] : st){
			cout << u  << "  "<< v << '\n';
	}
		
	return 0;
}

