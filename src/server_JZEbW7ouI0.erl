-module(server_JZEbW7ouI0).
-behaviour(gen_server).

%% API
-export([start_link/0, increment/0, decrement/0, get_count/0]).

%% gen_server callbacks
-export([init/1, handle_call/3, handle_cast/2, handle_info/2, terminate/2, code_change/3]).

-define(SERVER, ?MODULE).

-record(state, {count = 0}).

%%%===================================================================
%%% API
%%%===================================================================

start_link() ->
    gen_server:start_link({local, ?SERVER}, ?MODULE, [], []).

increment() ->
    gen_server:call(?SERVER, increment).

decrement() ->
    gen_server:call(?SERVER, decrement).

get_count() ->
    gen_server:call(?SERVER, get_count).

%%%===================================================================
%%% gen_server callbacks
%%%===================================================================

init([]) ->
    {ok, #state{}}.

handle_call(increment, _From, State = #state{count = Count}) ->
    {reply, ok, State#state{count = Count + 1}};
handle_call(decrement, _From, State = #state{count = Count}) ->
    {reply, ok, State#state{count = Count - 1}};
handle_call(get_count, _From, State = #state{count = Count}) ->
    {reply, Count, State}.

handle_cast(_Request, State) ->
    {noreply, State}.

handle_info(_Info, State) ->
    {noreply, State}.

terminate(_Reason, _State) ->
    ok.

code_change(_OldVsn, State, _Extra) ->
    {ok, State}.

%%%===================================================================
%%% Internal functions
%%%===================================================================