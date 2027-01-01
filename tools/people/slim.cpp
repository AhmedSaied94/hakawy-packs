// Makes the sculpted people light enough for phones. Edges are collapsed in the order that
// changes shape and colour least; the vertices that stay keep their own colour and bones.
#include <cstdio>
#include <cstdint>
#include <vector>
#include <queue>
#include <array>
#include <algorithm>
#include <cmath>
#include <set>
using namespace std;
const int D = 6;
struct Q { double a[21] = {}, b[6] = {}, c = 0; void add(const Q& o) { for (int i = 0; i < 21; i++) a[i] += o.a[i]; for (int i = 0; i < 6; i++) b[i] += o.b[i]; c += o.c; } };
typedef array<double, D> V;
double at(const Q& q, const V& v) { double s = q.c; int k = 0; for (int i = 0; i < D; i++) { s += 2 * q.b[i] * v[i]; for (int j = i; j < D; j++, k++) s += (i == j ? 1 : 2) * q.a[k] * v[i] * v[j]; } return s; }
Q plane(const V& p, const V& q, const V& r, double w) { // distance to the triangle's plane in shape-and-colour space
	V e1, e2; double l = 0; for (int i = 0; i < D; i++) { e1[i] = q[i] - p[i]; l += e1[i] * e1[i]; } l = sqrt(l) + 1e-18; for (auto& x : e1) x /= l;
	double d = 0; for (int i = 0; i < D; i++) { e2[i] = r[i] - p[i]; d += e2[i] * e1[i]; } l = 0; for (int i = 0; i < D; i++) { e2[i] -= d * e1[i]; l += e2[i] * e2[i]; } l = sqrt(l) + 1e-18; for (auto& x : e2) x /= l;
	double p1 = 0, p2 = 0, pp = 0; for (int i = 0; i < D; i++) { p1 += p[i] * e1[i]; p2 += p[i] * e2[i]; pp += p[i] * p[i]; }
	Q o; int k = 0; for (int i = 0; i < D; i++) for (int j = i; j < D; j++, k++) o.a[k] = w * ((i == j) - e1[i] * e1[j] - e2[i] * e2[j]);
	for (int i = 0; i < D; i++) o.b[i] = w * (p1 * e1[i] + p2 * e2[i] - p[i]); o.c = w * (pp - p1 * p1 - p2 * p2); return o;
}
int main(int c, char** v) { // in out fineTriangles colourWeight lightTriangles
	FILE* f = fopen(v[1], "rb"); uint32_t n, m; if (!f || fread(&n, 4, 1, f) != 1 || fread(&m, 4, 1, f) != 1) return 1;
	vector<uint8_t> raw(n * 18); vector<uint32_t> ix(m); if (fread(raw.data(), 1, raw.size(), f) != raw.size() || fread(ix.data(), 4, m, f) != m) return 2; fclose(f);
	int target = atoi(v[3]); double cw = atof(v[4]); vector<V> p(n);
	auto P = (int16_t*)raw.data(); uint8_t* C = raw.data() + n * 9; for (uint32_t i = 0; i < n; i++) for (int k = 0; k < 3; k++) { p[i][k] = P[i * 3 + k] / 12000.0; p[i][k + 3] = C[i * 3 + k] / 255.0 * cw; }
	int T = m / 3; vector<array<int, 3>> t(T); vector<char> dead(T, 0), gone(n, 0); vector<vector<int>> vt(n); vector<Q> q(n); vector<int> ver(n, 0);
	auto cross = [&](const V& a, const V& b, const V& d) { array<double, 3> u, w; for (int k = 0; k < 3; k++) u[k] = b[k] - a[k], w[k] = d[k] - a[k]; return array<double, 3>{ u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0] }; };
	int live = 0; for (int i = 0; i < T; i++) { t[i] = { (int)ix[i * 3], (int)ix[i * 3 + 1], (int)ix[i * 3 + 2] }; if (t[i][0] == t[i][1] || t[i][1] == t[i][2] || t[i][0] == t[i][2]) { dead[i] = 1; continue; } live++; auto x = cross(p[t[i][0]], p[t[i][1]], p[t[i][2]]); double A = sqrt(x[0] * x[0] + x[1] * x[1] + x[2] * x[2]) / 2 + 1e-9; Q k = plane(p[t[i][0]], p[t[i][1]], p[t[i][2]], A); for (int j : t[i]) { vt[j].push_back(i); q[j].add(k); } }
	auto shared = [&](int a, int b) { int s = 0; for (int i : vt[a]) if (!dead[i]) for (int j : t[i]) s += j == b; return s; };
	// open edges must stay where they are
	vector<char> edge(n, 0); for (int i = 0; i < T; i++) if (!dead[i]) for (int j = 0; j < 3; j++) { int a = t[i][j], b = t[i][(j + 1) % 3]; if (shared(a, b) == 1) edge[a] = edge[b] = 1; }
	struct E { double cost; int a, b, va, vb; bool operator<(const E& o) const { return cost > o.cost; } }; priority_queue<E> h;
	auto push = [&](int a, int b) { Q s = q[a]; s.add(q[b]); double ca = at(s, p[a]), cb = at(s, p[b]); double l = 0; for (int k = 0; k < 3; k++) l += pow(p[a][k] - p[b][k], 2); double x = 1e-9 * l; /* a goes to b */ if (!edge[a] || edge[b]) h.push({ cb + x, a, b, ver[a], ver[b] }); if (!edge[b] || edge[a]) h.push({ ca + x, b, a, ver[b], ver[a] }); };
	for (int i = 0; i < T; i++) if (!dead[i]) for (int j = 0; j < 3; j++) { int a = t[i][j], b = t[i][(j + 1) % 3]; if (a < b || shared(a, b) == 1) push(a, b); }
	auto run = [&](int target) { while (live > target && !h.empty()) { E e = h.top(); h.pop(); int a = e.a, b = e.b; if (gone[a] || gone[b] || ver[a] != e.va || ver[b] != e.vb) continue;
		int s = shared(a, b); if (!s) continue; if (edge[a] && edge[b] && s != 1) continue; set<int> na, nb; for (int i : vt[a]) if (!dead[i]) for (int j : t[i]) if (j != a) na.insert(j); for (int i : vt[b]) if (!dead[i]) for (int j : t[i]) if (j != b) nb.insert(j); int common = 0; for (int j : na) common += nb.count(j); if (common != s) continue;
		bool bad = false; for (int i : vt[a]) { if (dead[i]) continue; auto x = t[i]; if (x[0] == b || x[1] == b || x[2] == b) continue; auto o = cross(p[x[0]], p[x[1]], p[x[2]]); for (int& j : x) if (j == a) j = b; auto w = cross(p[x[0]], p[x[1]], p[x[2]]); double d = 0, lo = 0, lw = 0; for (int k = 0; k < 3; k++) d += o[k] * w[k], lo += o[k] * o[k], lw += w[k] * w[k]; if (d < .3 * sqrt(lo * lw)) { bad = true; break; } } if (bad) continue;
		for (int i : vt[a]) { if (dead[i]) continue; bool has = false; for (int j : t[i]) has |= j == b; if (has) { dead[i] = 1; live--; continue; } for (int& j : t[i]) if (j == a) j = b; vt[b].push_back(i); }
		gone[a] = 1; q[b].add(q[a]); ver[b]++; vt[b].erase(remove_if(vt[b].begin(), vt[b].end(), [&](int i) { return dead[i]; }), vt[b].end()); set<int> ring; for (int i : vt[b]) for (int j : t[i]) if (j != b) ring.insert(j); for (int j : ring) push(b, j); } };
	auto list = [&]() { vector<int> l; for (int i = 0; i < T; i++) if (!dead[i]) for (int j : t[i]) l.push_back(j); return l; }; run(target); auto fine = list(); run(atoi(v[5])); auto light = list();
	// the light body uses the first of the vertices, the fine one uses all
	vector<int> to(n, -1); int k = 0; vector<uint32_t> out; for (int j : light) { if (to[j] < 0) to[j] = k++; out.push_back(to[j]); } uint32_t LV = k, LI = out.size(); for (int j : fine) { if (to[j] < 0) to[j] = k++; out.push_back(to[j]); } vector<int> from(k); for (uint32_t i = 0; i < n; i++) if (to[i] >= 0) from[to[i]] = i;
	f = fopen(v[2], "wb"); uint32_t N = k, M = out.size(), FI = M - LI; fwrite(&N, 4, 1, f); fwrite(&FI, 4, 1, f); fwrite(&LV, 4, 1, f); fwrite(&LI, 4, 1, f); int off[] = { 0, 6, 9, 12, 13, 16 }, size[] = { 6, 3, 3, 1, 3, 2 }; for (int s = 0; s < 6; s++) for (int i = 0; i < k; i++) fwrite(&raw[(size_t)n * off[s] + (size_t)from[i] * size[s]], 1, size[s], f); fwrite(out.data(), 4, M, f); fclose(f); printf("%d -> %d and %d triangles, %d and %d vertices\n", T, FI / 3, LI / 3, N, LV);
}
