import java.util.*;
public class CampusRoutes {
    static List<String> shortest(Map<String,List<String>> graph,String start,String goal){
        if(!graph.containsKey(start)||!graph.containsKey(goal))return Collections.emptyList();
        Queue<String> q=new ArrayDeque<>(); Map<String,String> parent=new HashMap<>();
        q.add(start);parent.put(start,null);
        while(!q.isEmpty()){String u=q.remove();if(u.equals(goal)){List<String> path=new ArrayList<>();for(String v=u;v!=null;v=parent.get(v))path.add(v);Collections.reverse(path);return path;}
            for(String v:graph.getOrDefault(u,Collections.emptyList()))if(!parent.containsKey(v)){parent.put(v,u);q.add(v);}}
        return Collections.emptyList();
    }
    public static void main(String[] args){Map<String,List<String>> g=new HashMap<>();g.put("Hostel",Arrays.asList("Library","Cafe"));g.put("Library",Arrays.asList("Lab"));g.put("Cafe",Collections.emptyList());g.put("Lab",Collections.emptyList());
        List<String> path=shortest(g,"Hostel","Lab");if(!path.equals(Arrays.asList("Hostel","Library","Lab")))throw new AssertionError();if(!shortest(g,"Lab","Hostel").isEmpty())throw new AssertionError();System.out.println(path);System.out.println("Self-tests passed. Fictional campus graph.");}
}
