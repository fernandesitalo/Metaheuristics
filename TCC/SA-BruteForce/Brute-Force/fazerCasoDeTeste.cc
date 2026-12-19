#include <bits/stdc++.h>
using namespace std;

const int m = 10;
long double dist[m][m],custo_cabo[m][m],custo_trincheira[m][m];

int main(){
		
		int n;
		cin >> n;
	
	std::default_random_engine generator;
  std::uniform_real_distribution<long double> distribution1(0.75,1.0);
  std::uniform_real_distribution<long double> distribution2(2.0,4.0);
		

	vector<int> x(n),y(n);
	for(int i = 0 ; i < n ; ++i){
		cin >> x[i] >> y[i];
	}
			
	for(int i = 0 ; i < n ; ++i)
	for(int j = i ; j < n ; ++j)
		dist[i][j] = dist[j][i] = hypot(x[i]-x[j],y[i]-y[j]);
	
	for(int i = 0 ; i < n ; ++i){
		custo_cabo[i][i] = 0;
		custo_trincheira[i][i] = 0;
		for(int j = i+1 ; j < n ; ++j){
			custo_cabo[i][j] = custo_cabo[j][i] = dist[i][j] * distribution1(generator);
			custo_trincheira[i][j] = custo_trincheira[j][i] = dist[i][j] * distribution2(generator);
		}
	}
	
	
	freopen("caso_de_test","w",stdout);
	cout << n << '\n';
	for(int i = 0 ; i < n ; ++i){
		cout << x[i]  << " " << y[i] << '\n';
	}
	

	for(int i = 0 ; i < n ; ++i)
	for(int j = 0 ; j < n ; ++j)
		cout << custo_cabo[i][j] << '\n';
	
	
	for(int i = 0 ; i < n ; ++i)
	for(int j = 0 ; j < n ; ++j)
		cout << custo_trincheira[i][j] << '\n';
	
}
