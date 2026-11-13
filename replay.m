% Regenerate the "Duration" column of Fig. 5e in PMC11002016 from MATLAB's default random stream.
% Duration(i) = whole(i) + u(3480 + i) (0-based stream), whole(i) a multiple of 0.5 read from the
% published value as the multiple of 0.5 nearest to (published - draw). Runs in MATLAB and GNU Octave.
if exist('OCTAVE_VERSION', 'builtin')
    rand('state', load('mt19937_seed5489_state.txt'));   % MATLAB's default stream, as an Octave state
else
    rng('default');                                       % Mersenne Twister, seed 5489
end
u = rand(3600, 1);
draws = u(3481:3600);
t = dlmread('fig5e.csv', ',', 1, 0);                      % sheet_row, Duration, Height, Ca2+
pub = t(:, 2);
whole = round(2 * (pub - draws)) / 2;
gen = whole + draws;
ok = abs(pub - gen) <= 1e-12 & whole >= 1 & whole <= 5;
fprintf('largest |published - generated|: %.1e\n', max(abs(pub - gen)));
fprintf('%d of %d Duration cells reproduced in MATLAB/Octave (whole part + draw).\n', sum(ok), numel(pub));
