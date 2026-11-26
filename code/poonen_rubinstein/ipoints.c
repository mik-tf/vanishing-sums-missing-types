/* Exact count I(n) of interior intersection points of the diagonals of a regular n-gon.
   Usage: ipoints NLO NHI   (prints "n I(n) maxmult nsplit" per n; nsplit = exact splits of float clusters, expected 0)  n <= 255.
   Method: every interior crossing is a crossing of chords (a,c),(b,d), a<b<c<d.  With z_k = zeta^k,
   P = (u v (w+x) - w x (u+v)) / (u v - w x), u=z_a, v=z_c, w=z_b, x=z_d  (an element of Q(zeta_n)).
   Points are bucketed by long double coordinates (clusters split where a coordinate gap > 1e-13; equal points differ
   by < 1e-15, so clusters are separated truly; a float cluster is split exactly if needed) and EVERY member of a cluster is
   then proved equal to its first member by an exact test in Z[zeta_n] = Z[x]/Phi_n:
   N1*D2 - N2*D1 = 0 (16 root-of-unity terms reduced with the table x^k mod Phi_n, integer arithmetic).
     No float enters the final count except as the separation filter. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct { double x, y; uint8_t a, b, c, d; } Pt;
static int cmpx(const void *p, const void *q) { double u = ((Pt*)p)->x, v = ((Pt*)q)->x; return (u > v) - (u < v); }
static int cmpy(const void *p, const void *q) { double u = ((Pt*)p)->y, v = ((Pt*)q)->y; return (u > v) - (u < v); }
static int phi_n; static int32_t *T; static int n_;
static long phi_poly(int n, long *out) { /* returns degree; out[0..deg] */
  long num[600] = {0}; num[0] = -1; num[n] = 1; int dn = n;
  for (int d = 1; d < n; d++) if (n % d == 0) {
    long ph[600]; int dd = (int)phi_poly(d, ph); /* divide num by ph */
    long q[600] = {0};
    for (int i = dn - dd; i >= 0; i--) { long c = num[i + dd]; q[i] = c; for (int j = 0; j <= dd; j++) num[i + j] -= c * ph[j]; }
    dn -= dd; for (int i = 0; i <= dn; i++) num[i] = q[i];
  }
  for (int i = 0; i <= dn; i++) out[i] = num[i];
  return dn;
}
static void build_T(int n) {
  long ph[600]; phi_n = (int)phi_poly(n, ph); n_ = n;
  free(T); T = calloc((size_t)n * phi_n, sizeof(int32_t));
  long cur[600] = {0}; cur[0] = 1;
  for (int k = 0; k < n; k++) {
    for (int i = 0; i < phi_n; i++) { if (labs(cur[i]) > (1L<<28)) { fprintf(stderr, "overflow\n"); exit(2);} T[(size_t)k * phi_n + i] = (int32_t)cur[i]; }
    /* multiply by x */
    long top = cur[phi_n - 1];
    for (int i = phi_n - 1; i > 0; i--) cur[i] = cur[i - 1]; cur[0] = 0;
    for (int i = 0; i < phi_n; i++) cur[i] -= top * ph[i];
  }
}
static int exact_equal(int a, int b, int c, int d, int a2, int b2, int c2, int d2) {
  int n = n_; long acc[256]; memset(acc, 0, sizeof(long) * phi_n);
  int ne1[4] = {a+c+b, a+c+d, b+d+a, b+d+c}; int ns1[4] = {1, 1, -1, -1};
  int de1[2] = {a+c, b+d}; int ds1[2] = {1, -1};
  int ne2[4] = {a2+c2+b2, a2+c2+d2, b2+d2+a2, b2+d2+c2};
  int de2[2] = {a2+c2, b2+d2};
  for (int i = 0; i < 4; i++) for (int j = 0; j < 2; j++) {
    int e = (ne1[i] + de2[j]) % n; long s = ns1[i] * ds1[j]; /* + N1*D2 */
    const int32_t *t = T + (size_t)e * phi_n; for (int k = 0; k < phi_n; k++) acc[k] += s * t[k];
    e = (ne2[i] + de1[j]) % n; /* - N2*D1 */
    t = T + (size_t)e * phi_n; for (int k = 0; k < phi_n; k++) acc[k] -= s * t[k];
  }
  for (int k = 0; k < phi_n; k++) if (acc[k]) return 0;
  return 1;
}
int main(int argc, char **argv) {
  int lo = atoi(argv[1]), hi = atoi(argv[2]); const double TOL = 1e-13;
  for (int n = lo; n <= hi; n++) {
    build_T(n);
    long double co[256], si[256];
    for (int k = 0; k < n; k++) { long double t = 2.0L * acosl(-1.0L) * k / n; co[k] = cosl(t); si[k] = sinl(t); }
    size_t M = (size_t)n*(n-1)/2*(n-2)/3*(n-3)/4;
    Pt *P = malloc(M * sizeof(Pt)); size_t m = 0;
    for (int a = 0; a < n; a++) for (int b = a+1; b < n; b++) for (int c = b+1; c < n; c++) for (int d = c+1; d < n; d++) {
      long double ur = co[a]*co[c]-si[a]*si[c], ui = co[a]*si[c]+si[a]*co[c];       /* u v */
      long double wr = co[b]*co[d]-si[b]*si[d], wi = co[b]*si[d]+si[b]*co[d];       /* w x */
      long double spr = co[b]+co[d], spi = si[b]+si[d], tpr = co[a]+co[c], tpi = si[a]+si[c];
      long double nr = (ur*spr-ui*spi) - (wr*tpr-wi*tpi), ni = (ur*spi+ui*spr) - (wr*tpi+wi*tpr);
      long double dr = ur-wr, di = ui-wi, den = dr*dr+di*di;
      P[m].x = (double)((nr*dr+ni*di)/den); P[m].y = (double)((ni*dr-nr*di)/den);
      P[m].a=a; P[m].b=b; P[m].c=c; P[m].d=d; m++;
    }
    qsort(P, m, sizeof(Pt), cmpx);
    long count = 0, nsplit = 0; int maxmult = 0; size_t i = 0;
    while (i < m) {
      size_t j = i; while (j + 1 < m && P[j+1].x - P[j].x <= TOL) j++;
      if (j > i) qsort(P + i, j - i + 1, sizeof(Pt), cmpy);
      size_t s = i;
      for (size_t k = i; k <= j; k++) {
        int end = (k == j) || (P[k+1].y - P[k].y > TOL);
        if (end) { /* cluster s..k */
          { size_t reps[64]; int nr = 1; reps[0] = s; /* exact subgrouping: members equal to a rep join it */
            for (size_t q = s + 1; q <= k; q++) { int f = 0;
              for (int r = 0; r < nr && !f; r++) f = exact_equal(P[reps[r]].a,P[reps[r]].b,P[reps[r]].c,P[reps[r]].d,P[q].a,P[q].b,P[q].c,P[q].d);
              if (!f) { if (nr >= 64) { fprintf(stderr, "too many\n"); return 3; } reps[nr++] = q; nsplit++; } }
            count += nr - 1; }
          count++; if ((int)(k - s + 1) > maxmult) maxmult = (int)(k - s + 1); s = k + 1;
        }
      }
      i = j + 1;
    }
    printf("%d %ld %d %ld\n", n, count, maxmult, nsplit); fflush(stdout);
    free(P);
  }
  return 0;
}
